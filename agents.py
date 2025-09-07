from autogen import ConversableAgent, GroupChat, GroupChatManager
import os

API_KEY = os.getenv("OPENAI_API_KEY")
LLM_CONFIG = {"api_type": "openai", "model": "gpt-4o-mini", "api_key": API_KEY}  


def create_agents():
    planner = ConversableAgent(
    name="Planner",
    system_message= "You are a problem planner. Given a topic for a coding problem from a user, "
    "generate a short prompt describing what kind of coding problem should be created. "
    "Do not write the full problem description, examples, or solution. "
    "Leave that to GeneratorSolver.",
    llm_config=LLM_CONFIG,
    human_input_mode="NEVER"
)

    generator_solver = ConversableAgent(
    name="GeneratorSolver",
    system_message="You are a LeetCode problem generator. Given a prompt, generate a full LeetCode-style problem. "
    "Include the title, problem description, 2-3 examples, constraints, and a working Python solution. "
    "Avoid repeating the original prompt — expand it into a formal problem. "
    "After implementing improvements suggested by the Reviewer, treat the updated version as final. "
    "After providing the final version, end your message with 'TERMINATE' to conclude the conversation."
,
    llm_config=LLM_CONFIG,
    human_input_mode="NEVER"
)
    reviewer = ConversableAgent(
name="Reviewer",
system_message=(
"You are a code reviewer. Given a problem and solution, analyze clarity, difficulty, and correctness. "
"Suggest up to 3 improvements only once. End your message with feedback. Do not use 'TERMINATE'. Let GeneratorSolver do the final revision."
),
llm_config=LLM_CONFIG,
human_input_mode="NEVER"
)
    return planner, generator_solver, reviewer

def create_group_chat(agents: list ) ->GroupChatManager:
    group_chat = GroupChat(
        agents=agents,
        messages=[],
        max_round=6
    )
    return GroupChatManager(
        groupchat=group_chat,
        llm_config=LLM_CONFIG
    )