import json
import os
from datetime import datetime, timezone

LOG_FILE = "logs/execution_logs.json"


def log_execution(
    user_query,
    tool_name,
    arguments,
    result,
    status="success"
):
    os.makedirs("logs", exist_ok=True)

    log_entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "user_query": user_query,
        "tool_name": tool_name,
        "arguments": arguments,
        "result": result,
        "status": status
    }

    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            try:
                logs = json.load(file)
            except json.JSONDecodeError:
                logs = []
    else:
        logs = []

    logs.append(log_entry)

    with open(LOG_FILE, "w", encoding="utf-8") as file:
        json.dump(logs, file, indent=4)