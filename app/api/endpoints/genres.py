from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.genre import GenreRead
from app.crud.genre import GenreCRUD

router = APIRouter(prefix="/genres", tags=["Жанры"])

@router.get("", response_model=list[GenreRead], summary="Все жанры")
def get_genres(db: Session = Depends(get_db)):
    return GenreCRUD.get_all_genres(db)

@router.get("/{genre_id}", response_model=GenreRead, summary="Жанр по ID")
def get_genre(genre_id: int, db: Session = Depends(get_db)):
    genre = GenreCRUD.get_genre(db, genre_id)
    if not genre:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Жанр не найден")
    return genre
