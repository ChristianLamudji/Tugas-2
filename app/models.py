from pydantic import BaseModel, EmailStr, Field, validator
from datetime import datetime
from enum import Enum
import re

class Role(str, Enum):
    admin = "admin"
    staff = "staff"

class UserBase(BaseModel):
    username: str = Field(..., min_length=6, max_length=15, regex="^[a-z0-9]+$")
    email: EmailStr
    role: Role

class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=20)

    @validator("password")
    def validate_password(cls, v):
        if not re.search(r"[A-Z]", v):
            raise ValueError("Password must contain at least one uppercase letter")
        if not re.search(r"[a-z]", v):
            raise ValueError("Password must contain at least one lowercase letter")
        if not re.search(r"\d", v):
            raise ValueError("Password must contain at least one digit")
        if not re.search(r"[!@]", v):
            raise ValueError("Password must contain at least one special character (! or @)")
        return v

class User(UserBase):
    id: int
    created_at: datetime
    updated_at: datetime