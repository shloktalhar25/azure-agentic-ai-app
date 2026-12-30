
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class Message(BaseModel):
    role: str
    content: str
    timestamp: datetime


class Conversation(BaseModel):
    conversation_id: str
    title: str
    messages: List[Message]
    created_at: datetime
    updated_at: datetime


class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None
