"""
CRUD-Operationen für Snippets und Users.
"""
from sqlalchemy.orm import Session
from app import models, schemas


# ─── User ───

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


# ─── Snippets ───

def get_snippets(db: Session, user_id: int, skip: int = 0, limit: int = 100, search: str = None):
    query = db.query(models.Snippet).filter(
        (models.Snippet.owner_id == user_id) | (models.Snippet.is_public == True)
    )
    if search:
        query = query.filter(
            (models.Snippet.title.ilike(f"%{search}%")) |
            (models.Snippet.description.ilike(f"%{search}%")) |
            (models.Snippet.tags.ilike(f"%{search}%"))
        )
    return query.order_by(models.Snippet.created_at.desc()).offset(skip).limit(limit).all()


def get_snippet(db: Session, snippet_id: int, user_id: int):
    return db.query(models.Snippet).filter(
        models.Snippet.id == snippet_id,
        (models.Snippet.owner_id == user_id) | (models.Snippet.is_public == True)
    ).first()


def create_snippet(db: Session, snippet: schemas.SnippetCreate, user_id: int):
    db_snippet = models.Snippet(**snippet.model_dump(), owner_id=user_id)
    db.add(db_snippet)
    db.commit()
    db.refresh(db_snippet)
    return db_snippet


def update_snippet(db: Session, snippet_id: int, snippet_update: schemas.SnippetUpdate, user_id: int):
    db_snippet = db.query(models.Snippet).filter(
        models.Snippet.id == snippet_id,
        models.Snippet.owner_id == user_id
    ).first()
    if not db_snippet:
        return None
    update_data = snippet_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_snippet, key, value)
    db.commit()
    db.refresh(db_snippet)
    return db_snippet


def delete_snippet(db: Session, snippet_id: int, user_id: int):
    db_snippet = db.query(models.Snippet).filter(
        models.Snippet.id == snippet_id,
        models.Snippet.owner_id == user_id
    ).first()
    if not db_snippet:
        return None
    db.delete(db_snippet)
    db.commit()
    return db_snippet
