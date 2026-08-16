"""
Sensitive-information redaction for outgoing call tasks and incoming
transcripts/results. Deliberately simple, deterministic regex matching so
it's auditable and doesn't depend on an external model call.

This is a pre-dial + post-call control, not a substitute for CALL-E's own
"redacted logs" governance feature - it's the layer where *we* decide what
the user is allowed to send/see through our app.
"""

import re

_PATTERNS: dict[str, re.Pattern] = {
    "credit_card": re.compile(r"\b(?:\d[ -]*?){13,16}\b"),
    "ssn_like": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    "email": re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"),
    # naive phone matcher - deliberately broad since false positives here
    # are cheap (over-redaction) and false negatives are not
    "phone": re.compile(r"\+?\d[\d \-()]{7,}\d"),
}


def redact(text: str, keep_fields: set[str] | None = None) -> tuple[str, list[str]]:
    """
    Returns (redacted_text, list_of_categories_found).
    `keep_fields`: category names to leave un-redacted (e.g. the recipient's
    own phone number is expected to appear and shouldn't be masked).
    """
    keep_fields = keep_fields or set()
    found: list[str] = []
    out = text
    for category, pattern in _PATTERNS.items():
        if category in keep_fields:
            continue

        def _mask(match: re.Match, cat=category) -> str:
            found.append(cat)
            return f"[REDACTED_{cat.upper()}]"

        out = pattern.sub(_mask, out)
    return out, sorted(set(found))
