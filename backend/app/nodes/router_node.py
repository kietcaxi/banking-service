def run_router_node(state: dict) -> dict:
    priority = state.get("priority", "NORMAL")
    if priority == "HIGH":
        state["route"] = "urgent_queue"
    else:
        state["route"] = "standard_queue"
    return state