from fastapi import APIRouter, Response, status

from models.leave_model import LeaveCreate, LeaveResponse
from controllers import leave_controller

router = APIRouter()


# Create Leave
@router.post(
    "/leaves",
    response_model=LeaveResponse,
    status_code=status.HTTP_201_CREATED
)
def create_leave(leave: LeaveCreate):
    return leave_controller.create_leave(leave)


# Get All Leaves
@router.get(
    "/leaves",
    response_model=list[LeaveResponse]
)
def get_all_leaves():
    return leave_controller.get_all_leaves()


# Get Leave By ID
@router.get(
    "/leaves/{request_id}",
    response_model=LeaveResponse
)
def get_leave_by_id(request_id: int):
    return leave_controller.get_leave_by_id(request_id)


# Update Leave
@router.put(
    "/leaves/{request_id}",
    response_model=LeaveResponse
)
def update_leave(request_id: int, leave: LeaveCreate):
    return leave_controller.update_leave(request_id, leave)


# Delete Leave
@router.delete(
    "/leaves/{request_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_leave(request_id: int):
    leave_controller.delete_leave(request_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)