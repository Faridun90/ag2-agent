from agents import create_agents, create_group_chat_manager
from user import create_user_agent
import time

def main():
   planner, generator_solver, reviewer = create_agents()
   manager = create_group_chat_manager([planner, generator_solver, reviewer])
   user = create_user_agent()

   start_time = time.time()

   user.initiate_chat(manager, message="Generate a problem about 'string manipulation' in LeetCode style.", summary_method="last_msg")

   end_time = time.time()
   print(f"Total time taken: {end_time - start_time:.2f} seconds")