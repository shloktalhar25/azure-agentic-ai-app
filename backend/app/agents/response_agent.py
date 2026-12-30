
from autogen import AssistantAgent

from app.agents.research_agent import llm_config


response_agent = AssistantAgent(
    name="ResponseAgent",

    system_message="""
    You are the final response generation specialist.

    You receive research findings and analytical conclusions.

    Your responsibilities:
    1. Combine the research and analysis.
    2. Remove unnecessary repetition.
    3. Present the conclusions clearly.
    4. Use headings and bullet points where appropriate.
    5. Provide a practical and useful final answer.

    Do not introduce unsupported information.

    You are responsible for producing the final
    response that will be shown to the user.
    """,

    llm_config=llm_config,
    human_input_mode="NEVER",
    max_consecutive_auto_reply=1
)
