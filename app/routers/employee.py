from fastapi import APIRouter, Request
import secrets
import string

from ..models.schemas import UserInput

router = APIRouter()

@router.post("/add_employee")
def add_employee(request: Request, data: UserInput):
    db = request.app.state.client
    collection = db["company"]["employee"]

    check_username_availability = collection.find_one({"name": data.username})

    if check_username_availability:
        return {"detail": "username already exist, try another username"}
    
    check_user_id_availability = collection.find_one({"id": data.user_id})

    if check_user_id_availability:
        return {"detail": "user_id already exist, try another user_id"}
    
    task_id = get_unique_id()

    collection.insert_one(
        {"id": data.user_id,
        "name": data.username,
        "location": data.location,
        "task_id": task_id
        })
    
    return {
        "message": "employee added successfully",
        "id": data.user_id,
        "name": data.username,
        "location": data.location,
    }

def get_unique_id(prefix: str = "task", length: int = 4) -> str:
    uniqueid = "".join(secrets.choice(string.digits) for _ in range(length))
    return f"{prefix}{uniqueid}"