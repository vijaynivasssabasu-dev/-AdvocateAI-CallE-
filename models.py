from pydantic import BaseModel, Field
from typing import Optional, List

class DisputeRequest(BaseModel):
    user_phone: str = Field(..., description="The user's phone number to be verified and used as Caller ID")
    user_locale: str = Field("en-US", description="Language the user is speaking (e.g., te-IN for Telugu, hi-IN for Hindi)")
    company_name: str = Field(..., description="Company to call (e.g., Flipkart, Amazon)")
    company_phone: str = Field(..., description="Phone number of the company support")
    company_region: str = Field("US", description="Region of the company")
    order_id: Optional[str] = Field(None, description="Order or Ticket ID")
    problem_description: str = Field(..., description="Detailed problem in user's native language")
    desired_outcome: str = Field(..., description="What the user wants (e.g., Full Refund, Replacement)")

class ComposeResponse(BaseModel):
    call_id: str
    status: str
    strategy_brief: str = Field(..., description="The professional negotiation strategy sent to CALL-E")
    redacted_fields: List[str]
    recipient_locale: str
    reputation_risk: str

class CallStatusResponse(BaseModel):
    call_id: str
    status: str
    events: List[dict]

class CallResultResponse(BaseModel):
    call_id: str
    status: str
    structured_result: Optional[dict] = None
    result_summary_original: Optional[str] = None
    result_summary_translated: Optional[str] = None

class VerificationRequest(BaseModel):
    phone_number: str
    locale: str = "en-US"

class VerificationResponse(BaseModel):
    verification_id: str
    status: str = "pending"
    message: str
