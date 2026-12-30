
from fastapi import APIRouter, HTTPException
from datetime import datetime, timezone
from uuid import uuid4

from app.schemas.conversation import ChatRequest
from app.services.agent_service import run_agent_workflow
from app.services.conversation_store import (
    save_conversation,
    get_conversation,
    get_all_conversations
)

router = APIRouter(prefix="/api", tags=["Agent"])


@router.post("/chat")
async def chat(request: ChatRequest):

    try:
        now = datetime.now(timezone.utc)

        conversation_id = (
            str(uuid4())
            if not request.conversation_id or request.conversation_id == "string"
            else request.conversation_id
        )

        conversation = get_conversation(conversation_id)

        if conversation is None:
            conversation = {
                "conversation_id": conversation_id,
                "title": request.message[:50],
                "messages": [],
                "created_at": now.isoformat(),
                "updated_at": now.isoformat()
            }

        conversation["messages"].append({
            "role": "user",
            "content": request.message,
            "timestamp": now.isoformat()
        })

        response = run_agent_workflow(
            request.message,
            conversation_history=conversation["messages"]
        )

        conversation["messages"].append({
            "role": "assistant",
            "content": response,
            "timestamp": datetime.now(timezone.utc).isoformat()
        })

        save_conversation(conversation)

        return {
            "conversation_id": conversation_id,
            "response": response
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/conversations")
async def list_conversations():
    return get_all_conversations()


@router.get("/conversations/{conversation_id}")
async def retrieve_conversation(conversation_id: str):

    conversation = get_conversation(conversation_id)

    if conversation is None:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    return conversation
