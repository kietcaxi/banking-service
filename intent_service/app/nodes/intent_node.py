import json
from app.clients.ollama_client import OllamaClient
from app.core.settings import settings

INTENT_LIST = [
    "account_balance_inquiry",
    "fund_transfer",
    "loan_inquiry",
    "card_services",
    "transaction_dispute",
    "general_inquiry"
]

def detect_intent(message: str) -> dict:
    client = OllamaClient(
        base_url=settings.ollama_base_url,
        model_name=settings.intent_model_name
    )

    prompt = f"""You are a banking intent classifier.
Given a customer message, classify it into one of these intents:
{', '.join(INTENT_LIST)}

Customer message: "{message}"

Respond ONLY with a JSON object like this (no explanation):
{{"intent": "...", "confidence": 0.95, "reason": "..."}}
"""

    raw = client.chat(prompt)
    
    try:
        # Clean up potential markdown code blocks
        raw = raw.strip().strip("```json").strip("```").strip()
        result = json.loads(raw)
        return {
            "intent": result.get("intent", "general_inquiry"),
            "confidence": float(result.get("confidence", 0.5)),
            "reason": result.get("reason", "")
        }
    except Exception:
        return {
            "intent": "general_inquiry",
            "confidence": 0.5,
            "reason": "Failed to parse model response"
        }