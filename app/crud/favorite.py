from sqlalchemy.orm import Session
from app.models.favorite import Favorite
from app.models.movie import Movie

class FavoriteCRUD:
    @staticmethod
    def add_favorite_movie(db: Session, user_id: int, movie_id: int) -> Favorite:
        existing = db.query(Favorite).filter(
            Favorite.user_id == user_id,
            Favorite.movie_id == movie_id
        ).first()
        if existing:
            return existing

        fav = Favorite(user_id=user_id, movie_id=movie_id)
        db.add(fav)
        db.commit()
        db.refresh(fav)
        return fav

    @staticmethod
    def remove_favorite_movie(db: Session, user_id: int, movie_id: int) -> bool:
        fav = db.query(Favorite).filter(
            Favorite.user_id == user_id,
            Favorite.movie_id == movie_id
        ).first()
        if not fav:
            return False

        db.delete(fav)
        db.commit()
        return True

    @staticmethod
    def get_favorites(db: Session, user_id: int) -> list[Movie]:
        return (
            db.query(Movie)
            .join(Favorite, Movie.id == Favorite.movie_id)
            .filter(Favorite.user_id == user_id)
            .all()
        )
