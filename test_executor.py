
from executor import execute_tool

# Test 1: Downtime calculation
result1 = execute_tool(
    "calculate_downtime",
    {
        "hours": 5,
        "cost_per_hour": 2000
    }
)
print("Downtime Result:", result1)


# Test 2: Repair cost calculation
result2 = execute_tool(
    "estimate_repair_cost",
    {
        "parts_cost": 5000,
        "labor_cost": 3000
    }
)
print("\nRepair Cost Result:", result2)


# Test 3: Summary generation
result3 = execute_tool(
    "generate_summary",
    {
        "report_text": "Machine stopped due to overheating."
    }
)
print("\nSummary Result:", result3)


# Test 4: Invalid tool
try:
    execute_tool("unknown_tool", {})
except ValueError as e:
    print("\nInvalid Tool Test:", e)

# Test 5: Negative downtime hours
try:
    execute_tool(
        "calculate_downtime",
        {
            "hours": -5,
            "cost_per_hour": 2000
        }
    )
except Exception as e:
    print("\nNegative Hours Test: Passed")
    print("Error:", e)


# Test 6: Missing required argument
try:
    execute_tool(
        "estimate_repair_cost",
        {
            "parts_cost": 5000
        }
    )
except Exception as e:
    print("\nMissing Argument Test: Passed")
    print("Error:", e)


# Test 7: Negative repair cost
try:
    execute_tool(
        "estimate_repair_cost",
        {
            "parts_cost": -5000,
            "labor_cost": 3000
        }
    )
except Exception as e:
    print("\nNegative Repair Cost Test: Passed")
    print("Error:", e)
