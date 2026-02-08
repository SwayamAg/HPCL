import json
from backend.llm_client import call_llm


def run_with_schema(system, prompt, retries=2):
    for _ in range(retries):
        try:
            raw = call_llm(system, prompt)
            # print("RAW LLM OUTPUT:", raw)   # <- add this for debugging

            return json.loads(raw)
        except Exception:
            continue
    raise ValueError("LLM output could not be parsed as JSON")
