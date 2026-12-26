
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


def generate_summary(report_text: str):
    """Generate a simple maintenance report summary."""

    summary = report_text.strip()

    if len(summary) > 200:
        summary = summary[:197] + "..."

    return {
        "summary": summary
    }
