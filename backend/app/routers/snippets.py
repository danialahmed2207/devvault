"""
API-Router für Snippet-Operationen.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app import schemas, crud, models
from app.database import get_db
from app.auth import get_current_active_user

router = APIRouter(prefix="/snippets", tags=["snippets"])


@router.get("/", response_model=List[schemas.SnippetResponse])
def read_snippets(
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user)
):
    """Alle Snippets abrufen — eigene + öffentliche."""
    return crud.get_snippets(db, user_id=current_user.id, skip=skip, limit=limit, search=search)


@router.get("/{snippet_id}", response_model=schemas.SnippetResponse)
def read_snippet(
    snippet_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user)
):
    """Einzelnes Snippet abrufen."""
    snippet = crud.get_snippet(db, snippet_id=snippet_id, user_id=current_user.id)
    if not snippet:
        raise HTTPException(status_code=404, detail="Snippet nicht gefunden")
    return snippet


@router.post("/", response_model=schemas.SnippetResponse, status_code=201)
def create_snippet(
    snippet: schemas.SnippetCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user)
):
    """Neues Snippet erstellen."""
    return crud.create_snippet(db, snippet=snippet, user_id=current_user.id)


@router.put("/{snippet_id}", response_model=schemas.SnippetResponse)
def update_snippet(
    snippet_id: int,
    snippet_update: schemas.SnippetUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user)
):
    """Bestehendes Snippet aktualisieren."""
    updated = crud.update_snippet(db, snippet_id=snippet_id, snippet_update=snippet_update, user_id=current_user.id)
    if not updated:
        raise HTTPException(status_code=404, detail="Snippet nicht gefunden oder keine Berechtigung")
    return updated


@router.delete("/{snippet_id}")
def delete_snippet(
    snippet_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user)
):
    """Snippet löschen."""
    deleted = crud.delete_snippet(db, snippet_id=snippet_id, user_id=current_user.id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Snippet nicht gefunden oder keine Berechtigung")
    return {"message": "Snippet erfolgreich gelöscht"}
