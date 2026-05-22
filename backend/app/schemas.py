"""
Pydantic-Schemas für DevVault.
"""
from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List


# ─── User ───

class UserBase(BaseModel):
    username: str
    email: EmailStr


class UserCreate(UserBase):
    password: str


class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ─── Snippet ───

class SnippetBase(BaseModel):
    title: str
    description: Optional[str] = None
    code: str
    language: str = "plaintext"
    tags: Optional[str] = None
    is_public: bool = False


class SnippetCreate(SnippetBase):
    pass


class SnippetUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    code: Optional[str] = None
    language: Optional[str] = None
    tags: Optional[str] = None
    is_public: Optional[bool] = None


class SnippetResponse(SnippetBase):
    id: int
    owner_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
