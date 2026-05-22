"""
SQLAlchemy-Modelle für DevVault.
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, func
from app.database import Base


class Snippet(Base):
    __tablename__ = "snippets"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    code = Column(Text, nullable=False)
    language = Column(String, default="plaintext")
    tags = Column(String, nullable=True)  # comma-separated
    is_public = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
