def run_validation_node(state: dict) -> dict:
    if not state.get("draft_reply"):
        state["draft_reply"] = "We have received your request and will respond shortly."
    if not state.get("next_action"):
        state["next_action"] = "none"
    return state