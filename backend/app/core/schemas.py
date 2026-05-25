from pydantic import BaseModel
from typing import Optional

class AgentRequest(BaseModel):
    message: str

class AgentResponse(BaseModel):
    intent: str
    confidence: float
    priority: str
    policy: str
    draft_reply: str
    missing_info: Optional[str] = None
    next_action: str