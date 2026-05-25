import json
from app.clients.ollama_client import OllamaClient
from app.core.settings import settings

def run_draft_node(state: dict) -> dict:
    client = OllamaClient(
        base_url=settings.ollama_base_url,
        model_name=settings.ollama_model
    )

    prompt = f"""You are a professional banking assistant.

Customer message: "{state['message']}"
Detected intent: {state['intent']} (confidence: {state['confidence']:.2f})
Priority: {state['priority']}
Relevant policy: {state['policy']}

Write a helpful response. Reply ONLY with JSON:
{{
  "draft_reply": "...",
  "missing_info": "...",
  "next_action": "..."
}}
"""

    raw = client.chat(prompt)
    try:
        raw = raw.strip().strip("```json").strip("```").strip()
        result = json.loads(raw)
        state["draft_reply"] = result.get("draft_reply", "Thank you for contacting us.")
        state["missing_info"] = result.get("missing_info", "")
        state["next_action"] = result.get("next_action", "none")
    except Exception:
        state["draft_reply"] = "Thank you for contacting us. Our team will assist you shortly."
        state["missing_info"] = ""
        state["next_action"] = "escalate_to_human"

    return state