from datetime import datetime
from fastapi import HTTPException, status
from app.models import UserCreate

# database sementara (list in-memory)
users_db = []

# CREATE
def create_user(user: UserCreate):
    new_user = {
        "id": len(users_db) + 1,
        "username": user.username,
        "email": user.email,
        "role": user.role,
        "created_at": datetime.now(),
        "updated_at": datetime.now(),
    }
    users_db.append(new_user)
    return new_user

# READ ALL (admin only)
def read_all_users(role: str):
    if role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only admin can view all users")
    return users_db

# READ BY ID
def read_user(user_id: int, role: str):
    for user in users_db:
        if user["id"] == user_id:
            if role == "staff" and user["role"] == "staff" and user["id"] != user_id:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Staff can only view their own data")
            return user
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

# UPDATE (admin only)
def update_user(user_id: int, updated_data: UserCreate, role: str):
    if role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only admin can update users")
    for user in users_db:
        if user["id"] == user_id:
            user.update({
                "username": updated_data.username,
                "email": updated_data.email,
                "role": updated_data.role,
                "updated_at": datetime.now(),
            })
            return user
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

# DELETE (admin only)
def delete_user(user_id: int, role: str):
    if role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only admin can delete users")
    for i, user in enumerate(users_db):
        if user["id"] == user_id:
            return users_db.pop(i)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")