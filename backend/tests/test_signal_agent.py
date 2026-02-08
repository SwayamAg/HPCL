from backend.agents.signal_agent import run_signal_agent

TEXT = """
Sharma Infra Ltd has secured a highway construction contract in Rajasthan
and will install two hot-mix asphalt plants.
"""

result = run_signal_agent(TEXT)

print("\n=== SIGNAL AGENT OUTPUT ===")
print(result)
