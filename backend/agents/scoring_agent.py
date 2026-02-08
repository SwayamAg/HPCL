from backend.utils.mappings import REGION_MAP, NEXT_ACTIONS

def run_scoring_agent(signal_type, state, confidence):

    score = 40 + confidence

    if signal_type == "tender":
        score += 20

    urgency = "High" if score > 80 else "Medium"

    region = REGION_MAP.get(state, "Nearest DS Region")

    return {
        "score": score,
        "urgency": urgency,
        "assigned_region": region,
        "next_action": NEXT_ACTIONS.get(region, "Call procurement")
    }
