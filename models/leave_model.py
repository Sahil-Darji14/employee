from pydantic import BaseModel, Field


class LeaveCreate(BaseModel):
    employee_name: str = Field(..., min_length=2)
    leave_type: str = Field(..., min_length=2)
    days: int = Field(..., gt=0)


class LeaveResponse(BaseModel):
    request_id: int
    employee_name: str
    leave_type: str
    days: int