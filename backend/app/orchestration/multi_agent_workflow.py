
from autogen import UserProxyAgent, GroupChat, GroupChatManager

from app.agents.research_agent import research_agent, llm_config
from app.agents.analysis_agent import analysis_agent
from app.agents.response_agent import response_agent


# 1. Create a user proxy to initiate the workflow
user_proxy = UserProxyAgent(
    name="User",
    human_input_mode="NEVER",
    code_execution_config=False,
    llm_config=False
)


# 2. Define the execution sequence
def select_next_speaker(last_speaker, groupchat):

    if last_speaker is user_proxy:
        return research_agent

    elif last_speaker is research_agent:
        return analysis_agent

    elif last_speaker is analysis_agent:
        return response_agent

    elif last_speaker is response_agent:
        return None

    return None


# 3. Create the group chat
groupchat = GroupChat(
    agents=[
        user_proxy,
        research_agent,
        analysis_agent,
        response_agent
    ],
    messages=[],
    max_round=4,
    speaker_selection_method=select_next_speaker
)


# 4. Create the group chat manager
manager = GroupChatManager(
    name="MultiAgentManager",
    groupchat=groupchat,
    llm_config=llm_config
)


# 5. Execute the workflow
def run_multi_agent_workflow(message: str) -> str:
    try:
        chat_result = user_proxy.initiate_chat(
            manager,
            message=message,
            clear_history=True
        )

        for msg in reversed(groupchat.messages):
            if msg.get("name") == "ResponseAgent":
                return msg.get("content", "")

        raise RuntimeError("ResponseAgent did not produce a final response")

    except Exception as e:
        import traceback
        traceback.print_exc()
        raise