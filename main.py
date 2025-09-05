from agents import create_agents, create_group_chat
from user import create_user_agent
import time

def main():
    print("Starting multi-agent chat...\n")
    
    # Create agents
    planner, generator_solver, reviewer = create_agents()

    # Create manager using the group chat
    manager = create_group_chat([planner, generator_solver, reviewer])

    # Create user agent
    user = create_user_agent()

    # Run the chat
    start_time = time.time()
    
    user.initiate_chat(
        manager,
        message="Generate a problem about 'string manipulation' in LeetCode style.",
        summary_method="last_msg",
        enable_print=True  
    )
    
    end_time = time.time()
    print(f"\n✅ Total time taken: {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    main()
