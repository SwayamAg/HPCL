from pydantic import BaseModel
from backend.utils.llm_runner import run_with_schema


class SignalResult(BaseModel):
    industrial: bool
    signal_type: str   # tender | expansion | early | none


SYSTEM = """
You are an enterprise sales-intelligence classifier for HPCL.

Rules:
- Return ONLY valid JSON.
- No prose.
- No markdown.
- No explanations.
- signal_type must be one of: tender, expansion, early, none.
"""


FEWSHOT = """
EXAMPLE 1:
Text: Movie star launches clothing brand.
Output: {"industrial":false,"signal_type":"none"}

EXAMPLE 2:
Text: ABC Cement commissions captive power plant in Odisha.
Output: {"industrial":true,"signal_type":"expansion"}

EXAMPLE 3:
Text: State PWD floats tender for bituminous road resurfacing.
Output: {"industrial":true,"signal_type":"tender"}
"""


def run_signal_agent(text: str) -> SignalResult:

    prompt = f"""
{FEWSHOT}

NOW ANALYZE:

Text: {text}

Return JSON:
{{"industrial":true/false,"signal_type":"tender/expansion/early/none"}}
"""

    result = run_with_schema(SYSTEM, prompt)
    return SignalResult(**result)
