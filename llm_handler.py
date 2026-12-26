
import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv(override=True)

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

tools = [
    {
        "type": "function",
        "function": {
            "name": "calculate_downtime",
            "description": "Calculate machine downtime cost",
            "parameters": {
                "type": "object",
                "properties": {
                    "hours": {
                        "type": "number",
                        "description": "Downtime in hours"
                    },
                    "cost_per_hour": {
                        "type": "number",
                        "description": "Cost per hour"
                    }
                },
                "required": ["hours", "cost_per_hour"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "estimate_repair_cost",
            "description": "Calculate total repair cost",
            "parameters": {
                "type": "object",
                "properties": {
                    "parts_cost": {
                        "type": "number"
                    },
                    "labor_cost": {
                        "type": "number"
                    }
                },
                "required": ["parts_cost", "labor_cost"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "generate_summary",
            "description": "Generate a maintenance report summary",
            "parameters": {
                "type": "object",
                "properties": {
                    "report_text": {
                        "type": "string"
                    }
                },
                "required": ["report_text"]
            }
        }
    }
]


def get_tool_call(user_message):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": user_message
            }
        ],
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message

    if message.tool_calls:
        tool_call = message.tool_calls[0]

        return {
            "tool_name": tool_call.function.name,
            "arguments": json.loads(tool_call.function.arguments)
        }

    return {
        "tool_name": None,
        "arguments": None,
        "message": message.content
    }
