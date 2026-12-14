from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.models.movie import Movie

class MovieCRUD:
    @staticmethod
    def get_movie(db: Session, movie_id: int) -> Movie | None:
        return db.query(Movie).filter(Movie.id == movie_id).first()

    @staticmethod
    def get_movies(db: Session, page: int | None = None, status: str | None = None) -> list[Movie]:
        query = db.query(Movie)

        # Сортируем новинки по убыванию года выхода
        if status == "new":
            query = query.order_by(desc(Movie.year))

        # Пагинация: по 12 фильмов на страницу
        if page is not None and page > 0:
            limit = 12
            offset = (page - 1) * limit
            query = query.offset(offset).limit(limit)

        return query.all()

    @staticmethod
    def create_movie(db: Session, **movie_data) -> Movie:
        db_movie = Movie(**movie_data)
        db.add(db_movie)
        db.commit()
        db.refresh(db_movie)
        return db_movie
