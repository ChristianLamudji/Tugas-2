from fastapi import APIRouter, Query
from typing import List
from app import crud
from app.models import UserCreate, User
from users_api.app.routes import router as user_router

router = APIRouter()

@router.post("/", response_model=User)
def create_user(user: UserCreate):
    return crud.create_user(user)

@router.get("/", response_model=List[User])
def get_all_users(role: str = Query(...)):
    return crud.read_all_users(role)

@router.get("/{user_id}", response_model=User)
def get_user(user_id: int, role: str = Query(...)):
    return crud.read_user(user_id, role)

@router.put("/{user_id}", response_model=User)
def update_user(user_id: int, user: UserCreate, role: str = Query(...)):
    return crud.update_user(user_id, user, role)

@router.delete("/{user_id}")
def delete_user(user_id: int, role: str = Query(...)):
    return crud.delete_user(user_id, role)