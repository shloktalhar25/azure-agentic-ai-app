import os
from dotenv import load_dotenv
from autogen import AssistantAgent

load_dotenv(override=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
GROQ_BASE_URL = os.getenv(
    "GROQ_BASE_URL",
    "https://api.groq.com/openai/v1"
)

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing")


llm_config = {
    "config_list": [
        {
            "model": GROQ_MODEL,
            "api_type": "openai",
            "base_url": GROQ_BASE_URL,
            "api_key": GROQ_API_KEY,
        }
    ],
    "temperature": 0.3,
    "timeout": 60,
}


research_agent = AssistantAgent(
    name="ResearchAgent",
    system_message="""
    You are a professional research assistant.

    Your responsibilities:
    1. Understand the user's question.
    2. Break down complex topics.
    3. Provide accurate and structured explanations.
    4. Highlight important findings.
    5. Avoid inventing facts or sources.

    Return clear, concise and useful responses.
    """,
    llm_config=llm_config,
    human_input_mode="NEVER",
    max_consecutive_auto_reply=1
)
