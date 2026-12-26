
from llm_handler import get_tool_call

user_message = "Calculate downtime cost for 5 hours at 2000 rupees per hour."

result = get_tool_call(user_message)

print("User Request:", user_message)
print("\nGroq Tool Selection:")
print("Tool Name:", result["tool_name"])
print("Arguments:", result["arguments"])
