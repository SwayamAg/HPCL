import json
from backend.llm_client import call_llm


def run_with_schema(system, prompt, retries=2):
    for _ in range(retries):
        try:
            raw = call_llm(system, prompt)
            
            # Clean markdown code blocks if present
            raw_clean = raw.strip()
            if raw_clean.startswith("```"):
                # strip opening tag like ```json or ```
                first_newline = raw_clean.find("\n")
                if first_newline != -1:
                    raw_clean = raw_clean[first_newline:].strip()
                if raw_clean.endswith("```"):
                    raw_clean = raw_clean[:-3].strip()
            
            return json.loads(raw_clean)
        except Exception:
            continue
    raise ValueError("LLM output could not be parsed as JSON")

