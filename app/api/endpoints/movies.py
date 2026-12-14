from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.movie import MovieRead
from app.crud.movie import MovieCRUD

router = APIRouter(prefix="/movies", tags=["Фильмы"])

@router.get("", response_model=list[MovieRead], summary="Список фильмов")
def get_movies(
    page: int | None = Query(None, ge=1, description="Номер страницы (по 12 фильмов)"),
    status: str | None = Query(None, description="Фильтр: передайте 'new' для сортировки новинок"),
    db: Session = Depends(get_db)
):
    return MovieCRUD.get_movies(db, page=page, status=status)

@router.get("/{movie_id}", response_model=MovieRead, summary="Информация о фильме")
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = MovieCRUD.get_movie(db, movie_id)
    if not movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Фильм не найден")
    return movie
