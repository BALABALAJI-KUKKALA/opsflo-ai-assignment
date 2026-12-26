
from pydantic import ValidationError
from schemas import (
    DowntimeInput,
    RepairCostInput,
    SummaryInput
)

# Valid input
print("Valid Downtime:")
print(DowntimeInput(hours=5, cost_per_hour=2000))

print("\nValid Repair Cost:")
print(RepairCostInput(parts_cost=5000, labor_cost=3000))

print("\nValid Summary:")
print(SummaryInput(report_text="Machine requires maintenance"))

# Invalid input
print("\nInvalid Downtime Test:")

try:
    DowntimeInput(hours=-5, cost_per_hour=2000)
except ValidationError as e:
    print("Validation Error:")
    print(e)
