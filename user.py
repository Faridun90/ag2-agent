from autogen import UserProxyAgent

def create_user_agent() -> UserProxyAgent:
    return UserProxyAgent(name="User",
                          system_message="User who gives a coding topic.",
                          human_input_mode="TERMINATE",
                          code_execution_config= {
                              "use_docker": False
                          })