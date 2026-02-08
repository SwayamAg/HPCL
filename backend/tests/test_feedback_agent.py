from backend.agents.feedback_agent import run_feedback_agent

NOTE = "Customer already tied up with PSU supplier."

print("\n=== FEEDBACK AGENT OUTPUT ===")
print(run_feedback_agent(NOTE))
