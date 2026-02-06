from pydantic import BaseModel, EmailStr
from typing import Optional

# What we need from Otieno when he signs up
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    school_name: Optional[str] = None
    form_level: int = 4

# What we send back to the app (hiding the password!)
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    total_xp: int
    current_streak: int

    class Config:
        from_attributes = True