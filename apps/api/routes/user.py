from fastapi import APIRouter
from ..schemas import UserSchema

router = APIRouter()

@router.get("/users/{user_id}", response_model=UserSchema)
def get_user(user_id: int):
    # stub logic
    return UserSchema(id=user_id, name="Stub User")
