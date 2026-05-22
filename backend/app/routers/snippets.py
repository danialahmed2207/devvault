"""
API-Router für Snippet-Operationen.
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app import schemas, crud
from app.database import get_db

router = APIRouter(prefix="/snippets", tags=["snippets"])


@router.get("/", response_model=List[schemas.SnippetResponse])
def read_snippets(
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Alle Snippets abrufen — optional mit Suche."""
    return crud.get_snippets(db, skip=skip, limit=limit, search=search)


@router.get("/{snippet_id}", response_model=schemas.SnippetResponse)
def read_snippet(snippet_id: int, db: Session = Depends(get_db)):
    """Einzelnes Snippet anhand der ID abrufen."""
    snippet = crud.get_snippet(db, snippet_id=snippet_id)
    if not snippet:
        raise HTTPException(status_code=404, detail="Snippet nicht gefunden")
    return snippet


@router.post("/", response_model=schemas.SnippetResponse, status_code=201)
def create_snippet(snippet: schemas.SnippetCreate, db: Session = Depends(get_db)):
    """Neues Snippet erstellen."""
    return crud.create_snippet(db, snippet=snippet)


@router.put("/{snippet_id}", response_model=schemas.SnippetResponse)
def update_snippet(
    snippet_id: int,
    snippet_update: schemas.SnippetUpdate,
    db: Session = Depends(get_db)
):
    """Bestehendes Snippet aktualisieren."""
    updated = crud.update_snippet(db, snippet_id=snippet_id, snippet_update=snippet_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Snippet nicht gefunden")
    return updated


@router.delete("/{snippet_id}")
def delete_snippet(snippet_id: int, db: Session = Depends(get_db)):
    """Snippet löschen."""
    deleted = crud.delete_snippet(db, snippet_id=snippet_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Snippet nicht gefunden")
    return {"message": "Snippet erfolgreich gelöscht"}
