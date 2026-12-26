
from functions import (
    calculate_downtime,
    estimate_repair_cost,
    generate_summary
)

# Test 1: Downtime calculation
result1 = calculate_downtime(5, 2000)
print("Downtime Result:")
print(result1)

# Test 2: Repair cost calculation
result2 = estimate_repair_cost(5000, 3000)
print("\nRepair Cost Result:")
print(result2)

# Test 3: Maintenance summary
result3 = generate_summary(
    "The conveyor belt is making unusual noise and needs inspection."
)
print("\nMaintenance Summary:")
print(result3)
