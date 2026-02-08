from backend.agents.company_agent import run_company_agent

TEXT = "LMN Chemicals opens solvent plant in Dahej, Gujarat."

result = run_company_agent(TEXT)

print("\n=== COMPANY AGENT OUTPUT ===")
print(result)
