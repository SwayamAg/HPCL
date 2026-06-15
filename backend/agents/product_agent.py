from typing import List
from pydantic import BaseModel, Field
from backend.utils.llm_runner import run_with_schema


class ProductInference(BaseModel):
    products: List[str]
    reasons: List[str]
    confidence: int = Field(ge=0, le=100)


SYSTEM = """
You are HPCL Direct Sales product-mapping agent.

Rules:
- Recommend only HPCL DS products (like Bitumen, Lubricants, Fuels, Hexane, Toluene, etc.).
- Give max 3 products.
- Reasons must be short bullet phrases.
- JSON only.
- No hallucination.
- You MUST return a JSON object with exactly the keys: "products" (a list of strings representing the product names), "reasons" (a list of strings), and "confidence" (an integer from 0 to 100). Do not use any other keys or wrapper objects.
"""



FEWSHOT = """
EXAMPLE 1:
Text: ABC Infra won highway contract and is installing hot-mix plants.
Output:
{"products":["Bitumen"],"reasons":["Road construction requires asphalt binder","Hot-mix plant installation"],"confidence":90}

EXAMPLE 2:
Text: XYZ Shipping expands bunker fuel ops at Kochi port.
Output:
{"products":["Marine Bunker Fuel"],"reasons":["Port shipping operations detected"],"confidence":85}
"""


def run_product_agent(text: str) -> ProductInference:

    prompt = f"""
{FEWSHOT}

NOW ANALYZE:

Text: {text}

Return:
{{"products":[],"reasons":[],"confidence":0}}
"""

    result = run_with_schema(SYSTEM, prompt)
    return ProductInference(**result)
