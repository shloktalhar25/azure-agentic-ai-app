
from app.services.conversation_store import (
    save_conversation,
    get_conversation
)


def test_conversation_storage():

    conversation = {
        "conversation_id": "test-001",
        "title": "Azure Deployment",
        "messages": [
            {
                "role": "user",
                "content": "Explain Azure Container Apps"
            }
        ],
        "created_at": "2026-12-29T10:00:00+00:00"
    }

    save_conversation(conversation)

    result = get_conversation("test-001")

    assert result is not None
    assert result["title"] == "Azure Deployment"
    assert len(result["messages"]) == 1
