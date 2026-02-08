from pydantic import BaseModel
from backend.utils.llm_runner import run_with_schema


class FeedbackSummary(BaseModel):
    reason: str
    impact: str   # lower_priority | neutral | boost_priority


SYSTEM = """
You summarize sales feedback into learning signals.

Rules:
- JSON only.
- No prose.
- impact must be one of:
  lower_priority, neutral, boost_priority
"""


FEWSHOT = """
EXAMPLE:
Input: Customer already tied up with PSU supplier.
Output: {"reason":"Existing supplier contract","impact":"lower_priority"}
"""


def run_feedback_agent(note: str) -> FeedbackSummary:

    prompt = f"""
{FEWSHOT}

NOW:

Input: {note}

Return:
{{"reason":"","impact":""}}
"""

    result = run_with_schema(SYSTEM, prompt)
    return FeedbackSummary(**result)


def store_feedback(lead_id: int, status: str) -> None:
    """Record feedback for a lead (e.g. won, lost, pending). No-op stub; add DB persistence as needed."""
    # TODO: persist to database when storage is added
    pass
