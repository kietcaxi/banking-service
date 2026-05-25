from app.data.policies import get_policy

def run_policy_node(state: dict) -> dict:
    intent = state.get("intent", "general_inquiry")
    state["policy"] = get_policy(intent)
    return state