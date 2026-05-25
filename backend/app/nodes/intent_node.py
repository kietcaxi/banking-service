from app.clients.grpc_intent_client import GrpcIntentClient
from app.core.settings import settings

def run_intent_node(state: dict) -> dict:
    client = GrpcIntentClient(
        host=settings.intent_service_host,
        port=settings.intent_service_port
    )
    result = client.recognize(state["message"])
    state["intent"] = result["intent"]
    state["confidence"] = result["confidence"]
    state["reason"] = result["reason"]
    return state