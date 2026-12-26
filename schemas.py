
from pydantic import BaseModel, Field


class DowntimeInput(BaseModel):
    hours: float = Field(gt=0)
    cost_per_hour: float = Field(gt=0)


class RepairCostInput(BaseModel):
    parts_cost: float = Field(ge=0)
    labor_cost: float = Field(ge=0)


class SummaryInput(BaseModel):
    report_text: str = Field(min_length=5)
