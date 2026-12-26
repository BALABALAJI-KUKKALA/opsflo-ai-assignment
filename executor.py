
from functions import (
    calculate_downtime,
    estimate_repair_cost,
    generate_summary
)

from schemas import (
    DowntimeInput,
    RepairCostInput,
    SummaryInput
)


def execute_tool(tool_name, arguments):

    if tool_name == "calculate_downtime":
        data = DowntimeInput(**arguments)
        return calculate_downtime(**data.model_dump())

    elif tool_name == "estimate_repair_cost":
        data = RepairCostInput(**arguments)
        return estimate_repair_cost(**data.model_dump())

    elif tool_name == "generate_summary":
        data = SummaryInput(**arguments)
        return generate_summary(**data.model_dump())

    else:
        raise ValueError(f"Unknown tool: {tool_name}")
