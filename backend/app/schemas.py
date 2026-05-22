"""
Pydantic-Schemas für DevVault.
"""
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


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
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
