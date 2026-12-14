from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.crud.movie import MovieCRUD
from app.crud.favorite import FavoriteCRUD
from app.api.dependencies import get_current_user

router = APIRouter(prefix="/favorites", tags=["Избранное"])


@router.post("/movies/{movie_id}", status_code=status.HTTP_201_CREATED, summary="Добавить в избранное")
def add_to_favorites(
        movie_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    movie = MovieCRUD.get_movie(db, movie_id)
    if not movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Фильм не найден")

    FavoriteCRUD.add_favorite_movie(db, current_user.id, movie_id)
    return {"message": "Фильм добавлен в избранное"}


@router.delete("/movies/{movie_id}", summary="Удалить из избранного")
def remove_from_favorites(
        movie_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    removed = FavoriteCRUD.remove_favorite_movie(db, current_user.id, movie_id)
    if not removed:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Фильм не найден в списке избранного"
        )
    return {"message": "Фильм удален из избранного"}
