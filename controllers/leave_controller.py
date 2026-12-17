from fastapi import HTTPException

leaves = []
next_id = 1


# Create Leave
def create_leave(leave):
    global next_id

    new_leave = {
        "request_id": next_id,
        **leave.model_dump()
    }

    leaves.append(new_leave)
    next_id += 1

    return new_leave


# Get All Leaves
def get_all_leaves():
    return leaves


# Get Leave By ID
def get_leave_by_id(request_id):
    for leave in leaves:
        if leave["request_id"] == request_id:
            return leave

    raise HTTPException(
        status_code=404,
        detail="Leave not found"
    )


# Update Leave
def update_leave(request_id, leave_data):
    for leave in leaves:
        if leave["request_id"] == request_id:
            leave.update(leave_data.model_dump())
            return leave

    raise HTTPException(
        status_code=404,
        detail="Leave not found"
    )


# Delete Leave
def delete_leave(request_id):
    for leave in leaves:
        if leave["request_id"] == request_id:
            leaves.remove(leave)
            return

    raise HTTPException(
        status_code=404,
        detail="Leave not found"
    )