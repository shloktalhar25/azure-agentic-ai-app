
from app.orchestration.multi_agent_workflow import (
    run_multi_agent_workflow
)


def run_agent_workflow(
    message: str,
    conversation_history: list = None
) -> str:

    context = ""

    if conversation_history:
        context = "\n".join(
            [
                f"{msg['role'].upper()}: {msg['content']}"
                for msg in conversation_history
            ]
        )

    enriched_message = message

    if context:
        enriched_message = f"""
Previous conversation:

{context}

Current user question:
{message}

Use the previous conversation to understand context.
"""

    return run_multi_agent_workflow(enriched_message)
