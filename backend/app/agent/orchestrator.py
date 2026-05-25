from app.nodes.intent_node import run_intent_node
from app.nodes.priority_node import run_priority_node
from app.nodes.policy_node import run_policy_node
from app.nodes.draft_node import run_draft_node
from app.nodes.validation_node import run_validation_node
from app.nodes.router_node import run_router_node

def run_agent(message: str) -> dict:
    state = {"message": message}
    
    state = run_intent_node(state)
    state = run_priority_node(state)
    state = run_policy_node(state)
    state = run_draft_node(state)
    state = run_validation_node(state)
    state = run_router_node(state)
    
    return state