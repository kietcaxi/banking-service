HIGH_PRIORITY_INTENTS = ["transaction_dispute", "card_services", "fund_transfer"]

def run_priority_node(state: dict) -> dict:
    intent = state.get("intent", "general_inquiry")
    state["priority"] = "HIGH" if intent in HIGH_PRIORITY_INTENTS else "NORMAL"
    return state