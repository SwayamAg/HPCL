from pydantic import BaseModel
from backend.utils.llm_runner import run_with_schema


class CompanyCard(BaseModel):
    company_name: str
    industry: str
    state: str
    activity: str


SYSTEM = """
You are an enterprise data extraction agent for HPCL Direct Sales.

Rules:
- Output ONLY valid JSON.
- Do NOT add markdown or explanation.
- Do NOT leave fields empty if information is present.
- Infer industry if obvious.
- State must be Indian state if mentioned.
- Activity should summarize what the company is doing.
"""


FEWSHOT = """
EXAMPLE 1:
Text: LMN Chemicals opens solvent manufacturing plant in Dahej, Gujarat.
Output:
{"company_name":"LMN Chemicals","industry":"Chemicals","state":"Gujarat","activity":"Solvent manufacturing plant"}

EXAMPLE 2:
Text: Sharma Infra Ltd secured a highway construction contract in Rajasthan.
Output:
{"company_name":"Sharma Infra Ltd","industry":"Infrastructure","state":"Rajasthan","activity":"Highway construction project"}
"""


def run_company_agent(text: str) -> CompanyCard:

    prompt = f"""
{FEWSHOT}

NOW ANALYZE:

Text: {text}

Return JSON:
{{
  "company_name":"",
  "industry":"",
  "state":"",
  "activity":""
}}
"""

    result = run_with_schema(SYSTEM, prompt)
    return CompanyCard(**result)
