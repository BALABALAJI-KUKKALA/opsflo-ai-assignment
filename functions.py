
from groq import Groq
import os
from dotenv import load_dotenv

def calculate_downtime(hours: float, cost_per_hour: float):
    """Calculate the total cost of machine downtime."""

    total_cost = hours * cost_per_hour

    return {
        "hours": hours,
        "cost_per_hour": cost_per_hour,
        "total_downtime_cost": total_cost
    }


def estimate_repair_cost(parts_cost: float, labor_cost: float):
    """Calculate the total machine repair cost."""

    total_cost = parts_cost + labor_cost

    return {
        "parts_cost": parts_cost,
        "labor_cost": labor_cost,
        "total_repair_cost": total_cost
    }



load_dotenv(override=True)


def generate_summary(report_text: str):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": "You are a maintenance report assistant. Summarize reports in 2-3 simple, clear sentences. Include the problem, action taken, and current status."
            },
            {
                "role": "user",
                "content": report_text
            }
        ],
        temperature=0.3
    )

    summary = response.choices[0].message.content.strip()

    return {"summary": summary}