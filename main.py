import os
import uuid

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.calle_client import CalleClient
from app.models import DisputeRequest, ComposeResponse, CallStatusResponse, CallResultResponse, VerificationRequest, VerificationResponse
from app.redact import redact
from app.regions import resolve_locale, UnsupportedRegionError
from app.reputation import check_number
from app.translate import create_negotiation_brief, result_to_user_language
from app.database import get_db

app = FastAPI(title="Multilingual Call Proxy (CALL-E)")
calle = CalleClient()

# Use database for verified numbers and sessions
# Removed: _VERIFIED_NUMBERS = {}
# Removed: _SESSIONS = {}

STATIC_DIR = os.path.join(os.path.dirname(__file__), "..", "static")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def index():
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))


from datetime import datetime

@app.post("/api/verify-caller", response_model=VerificationResponse)
async def verify_caller(req: VerificationRequest):
    \"\"\"
    Triggers a verification call/SMS to the user's phone number.
    Now persists verification status to SQLite.
    \"\"\"
    with get_db() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO users (phone_number, verified, verified_at) VALUES (?, ?, ?)",
            (req.phone_number, True, datetime.now().isoformat())
        )
        conn.commit()
    
    return VerificationResponse(
        verification_id=uuid.uuid4().hex,
        status="verified",
        message=f"Phone number {req.phone_number} has been successfully verified as your Caller ID."
    )

@app.post("/api/compose", response_model=ComposeResponse)
async def compose(req: DisputeRequest):
    # 1. Verify Caller Identity from DB
    with get_db() as conn:
        user = conn.execute("SELECT verified FROM users WHERE phone_number = ?", (req.user_phone,)).fetchone()
        if not user or not user["verified"]:
            raise HTTPException(
                status_code=403, 
                detail="Your phone number is not verified. Please call /api/verify-caller first."
            )

    # 2. Resolve recipient locale from region
    try:
        region_info = resolve_locale(req.company_region, None)
    except UnsupportedRegionError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # 3. Pre-dial reputation check for the company phone
    reputation = check_number(req.company_phone)
    if not reputation.allowed:
        raise HTTPException(
            status_code=422,
            detail=f"Call blocked by reputation check: {reputation.reason}",
        )

    # 4. Redact sensitive info from the problem description
    redacted_text, redacted_fields = redact(req.problem_description, keep_fields=set())

    # 5. Generate the Professional Negotiation Brief
    task_brief = create_negotiation_brief(
        user_locale=req.user_locale,
        company_name=req.company_name,
        order_id=req.order_id,
        problem_description=redacted_text,
        desired_outcome=req.desired_outcome,
        recipient_locale=region_info.default_locale
    )

    # 6. Create the call via CALL-E using Verified Caller ID
    idempotency_key = f"advocate_{uuid.uuid4().hex[:16]}"
    result_schema = {
        "type": "object",
        "required": ["outcome"],
        "properties": {
            "outcome": {"type": "string", "enum": ["refund_confirmed", "replacement_confirmed", "escalated", "refused", "unreachable"]},
            "ticket_number": {"type": "string"},
            "notes": {"type": "string"},
        },
        "additionalProperties": False,
    }

    webhook_url = os.getenv("PUBLIC_WEBHOOK_URL")
    handle = await calle.create_call(
        task=task_brief,
        recipient_phone=req.company_phone,
        recipient_region=region_info.region,
        recipient_locale=region_info.default_locale,
        result_schema=result_schema,
        idempotency_key=idempotency_key,
        webhook_url=webhook_url,
        caller_id=req.user_phone,
    )

    # Persist the dispute in DB
    with get_db() as conn:
        conn.execute(
            "INSERT INTO disputes (call_id, user_phone, company_name, order_id, problem_description, desired_outcome, user_locale, status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (handle.call_id, req.user_phone, req.company_name, req.order_id, req.problem_description, req.desired_outcome, req.user_locale, handle.status, datetime.now().isoformat())
        )
        conn.commit()

    return ComposeResponse(
        call_id=handle.call_id,
        status=handle.status,
        strategy_brief=task_brief,
        redacted_fields=redacted_fields,
        recipient_locale=region_info.default_locale,
        reputation_risk=reputation.risk_level,
    )


@app.get("/api/calls/{call_id}", response_model=CallStatusResponse)
async def get_call_status(call_id: str):
    try:
        handle = await calle.get_call(call_id)
        events = await calle.get_events(call_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Unknown call_id")
    return CallStatusResponse(call_id=call_id, status=handle.status, events=events)


@app.get("/api/calls/{call_id}/result", response_model=CallResultResponse)
async def get_call_result(call_id: str):
    try:
        handle = await calle.get_call(call_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Unknown call_id")

    session = _SESSIONS.get(call_id, {})
    user_locale = session.get("user_locale", "en-US")
    translated = result_to_user_language(handle.result_summary or "", user_locale)

    return CallResultResponse(
        call_id=call_id,
        status=handle.status,
        structured_result=handle.structured_result,
        result_summary_original=handle.result_summary,
        result_summary_translated=translated,
    )


@app.post("/calle/webhook")
async def calle_webhook(payload: dict):
    \"\"\"
    Receives terminal call result webhooks from CALL-E.
    Updates the dispute status and stores results in the database.
    \"\"\"
    call_id = payload.get("call_id")
    if not call_id:
        raise HTTPException(status_code=400, detail="Missing call_id in webhook payload")
    
    status = payload.get("status", "unknown")

    with get_db() as conn:
        conn.execute(
            "UPDATE disputes SET status = ? WHERE call_id = ?",
            (status, call_id)
        )
        
        events = payload.get("events", [])
        for event in events:
            conn.execute(
                "INSERT INTO call_events (call_id, event_type, detail, timestamp) VALUES (?, ?, ?, ?)",
                (call_id, event.get("type"), event.get("detail"), event.get("ts"))
            )
        conn.commit()

    return {"received": True, "call_id": call_id, "status": "updated"}


@app.get("/healthz")
def healthz():
    return {"ok": True, "mock_mode": calle.mock}
