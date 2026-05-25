from fastapi import FastAPI
from app.core.schemas import AgentRequest, AgentResponse
from app.core.settings import settings
from app.agent.orchestrator import run_agent

app = FastAPI(title="Banking AI Agent API")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/config")
def config():
    return {
        "intent_service_host": settings.intent_service_host,
        "intent_service_port": settings.intent_service_port,
        "ollama_base_url": settings.ollama_base_url,
        "ollama_model": settings.ollama_model
    }

@app.post("/run-agent", response_model=AgentResponse)
def run_agent_endpoint(request: AgentRequest):
    result = run_agent(request.message)
    return AgentResponse(
        intent=result["intent"],
        confidence=result["confidence"],
        priority=result["priority"],
        policy=result["policy"],
        draft_reply=result["draft_reply"],
        missing_info=result.get("missing_info", ""),
        next_action=result["next_action"]
    )