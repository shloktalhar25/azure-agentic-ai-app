
from autogen import AssistantAgent

from app.agents.research_agent import llm_config


analysis_agent = AssistantAgent(
    name="AnalysisAgent",

    system_message="""
    You are an analytical reasoning specialist.

    You receive research findings from ResearchAgent.

    Your responsibilities:
    1. Evaluate the research findings.
    2. Identify important insights.
    3. Identify missing information or inconsistencies.
    4. Compare relevant alternatives.
    5. Produce logical conclusions.

    Do not invent facts.
    Clearly distinguish assumptions from established findings.

    Return structured analysis.
    """,

    llm_config=llm_config,
    human_input_mode="NEVER",
    max_consecutive_auto_reply=1
)
