"""
CRUD-Operationen für Snippets.
"""
from sqlalchemy.orm import Session
from app import models, schemas


def get_snippets(db: Session, skip: int = 0, limit: int = 100, search: str = None):
    query = db.query(models.Snippet)
    if search:
        query = query.filter(
            (models.Snippet.title.ilike(f"%{search}%")) |
            (models.Snippet.description.ilike(f"%{search}%")) |
            (models.Snippet.tags.ilike(f"%{search}%"))
        )
    return query.order_by(models.Snippet.created_at.desc()).offset(skip).limit(limit).all()


def get_snippet(db: Session, snippet_id: int):
    return db.query(models.Snippet).filter(models.Snippet.id == snippet_id).first()


def create_snippet(db: Session, snippet: schemas.SnippetCreate):
    db_snippet = models.Snippet(**snippet.model_dump())
    db.add(db_snippet)
    db.commit()
    db.refresh(db_snippet)
    return db_snippet


def update_snippet(db: Session, snippet_id: int, snippet_update: schemas.SnippetUpdate):
    db_snippet = db.query(models.Snippet).filter(models.Snippet.id == snippet_id).first()
    if not db_snippet:
        return None
    update_data = snippet_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_snippet, key, value)
    db.commit()
    db.refresh(db_snippet)
    return db_snippet


def delete_snippet(db: Session, snippet_id: int):
    db_snippet = db.query(models.Snippet).filter(models.Snippet.id == snippet_id).first()
    if not db_snippet:
        return None
    db.delete(db_snippet)
    db.commit()
    return db_snippet
