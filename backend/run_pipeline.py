from backend.agents.signal_agent import run_signal_agent
from backend.agents.company_agent import run_company_agent
from backend.agents.product_agent import run_product_agent
from backend.agents.scoring_agent import run_scoring_agent
# ---- SAMPLE INPUT ----
RAW_TEXT = """
Sharma Infra Ltd has secured a highway construction contract in Rajasthan
and will install two hot-mix asphalt plants.
"""

print("\n===== RAW SIGNAL =====")
print(RAW_TEXT)

# -------- AGENT 1 ----------
signal = run_signal_agent(RAW_TEXT)

if not signal.industrial:
    print("\n❌ Not an industrial signal. Exiting.")
    exit()

print("\n===== SIGNAL AGENT =====")
print(signal)

# -------- AGENT 2 ----------
company = run_company_agent(RAW_TEXT)
print("\n===== COMPANY CARD =====")
print(company)

# -------- AGENT 3 ----------
product = run_product_agent(RAW_TEXT)
print("\n===== PRODUCT INFERENCE =====")
print(product)

# -------- AGENT 4 ----------
scoring = run_scoring_agent(
    signal.signal_type,
    company.state,
    product.confidence
)

print("\n===== SCORING + ROUTING =====")
print(scoring)

# -------- FINAL LEAD --------
lead = {
    **company.model_dump(),
    **product.model_dump(),
    **scoring
}

print("\n===== FINAL LEAD OBJECT =====")
for k, v in lead.items():
    print(f"{k}: {v}")

