from backend.agents.scoring_agent import run_scoring_agent

result = run_scoring_agent(
    signal_type="tender",
    state="Rajasthan",
    confidence=90
)

print("\n=== SCORING AGENT OUTPUT ===")
print(result)
