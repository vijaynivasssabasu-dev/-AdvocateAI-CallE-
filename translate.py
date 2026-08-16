"""
Negotiation and Translation layer for AdvocateAI.

This layer transforms a user's complaint in their native language into a 
professional, firm, and strategized negotiation brief for CALL-E.

Workflow:
  - User Input (Native Lang) -> Professional English Negotiation Strategy -> CALL-E Task
  - CALL-E Result -> User's Native Language
"""

import os

_anthropic_client = None


def _get_client():
    global _anthropic_client
    if _anthropic_client is None and os.getenv("ANTHROPIC_API_KEY"):
        from anthropic import Anthropic

        _anthropic_client = Anthropic()
    return _anthropic_client


def _generate_ai_text(prompt: str) -> str:
    client = _get_client()
    if client is None:
        return "FALLBACK: [Translation key not set. Please provide ANTHROPIC_API_KEY]"

    resp = client.messages.create(
        model="claude-3-5-sonnet-20240620",
        max_tokens=1000,
        messages=[
            {"role": "user", "content": prompt}
        ],
    )
    parts = [b.text for b in resp.content if getattr(b, "type", None) == "text"]
    return "".join(parts).strip()


def create_negotiation_brief(
    user_locale: str,
    company_name: str,
    order_id: str | None,
    problem_description: str,
    desired_outcome: str,
    recipient_locale: str,
) -> str:
    """
    Transforms a raw user complaint into a high-pressure, professional 
    negotiation strategy for CALL-E.
    """
    
    prompt = (
        f"You are an expert Consumer Rights Advocate and Professional Negotiator. "
        f"Your goal is to turn a customer's raw complaint into a highly effective "
        f"instructional brief for an AI voice agent (CALL-E) that will make the actual call.\n\n"
        f"USER CONTEXT:\n"
        f"- User Locale: {user_locale}\n"
        f"- Target Company: {company_name}\n"
        f"- Order ID: {order_id or 'Not provided'}\n"
        f"- Problem: {problem_description}\n"
        f"- Desired Outcome: {desired_outcome}\n\n"
        f"INSTRUCTIONS FOR THE AI VOICE AGENT (CALL-E):\n"
        f"1. Use a firm, professional, and confident tone. Do not be apologetic.\n"
        f"2. Clearly state the Order ID and the specific failure of the company.\n"
        f"3. Push for the Desired Outcome. If the agent refuses, ask for a supervisor or mention consumer protection rights.\n"
        f"4. Conduct the call in the target language: {recipient_locale}.\n"
        f"5. Do not accept generic vouchers if the user wants a cash refund.\n\n"
        f"Please output ONLY the final detailed task brief for CALL-E. "
        f"The brief should be in English (as it is instructions TO the AI), "
        f"but explicitly tell the AI to SPEAK to the recipient in {recipient_locale}."
    )

    return _generate_ai_text(prompt)


def result_to_user_language(result_text: str, user_locale: str) -> str:
    """Translate CALL-E's result/summary back into the user's native language."""
    if not result_text or user_locale.split("-")[0] == "en":
        return result_text

    prompt = (
        f"Translate the following call result summary into the language for locale '{user_locale}'. "
        f"Ensure the tone is clear and encouraging. Return ONLY the translated text:\n\n"
        f"{result_text}"
    )
    return _generate_ai_text(prompt)
