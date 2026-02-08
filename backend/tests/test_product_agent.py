from backend.agents.product_agent import run_product_agent

TEXT = """
ABC Infra won highway contract and is installing hot-mix plants.
"""

result = run_product_agent(TEXT)

print("\n=== PRODUCT AGENT OUTPUT ===")
print(result)
