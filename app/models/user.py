from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    favorite_genre_id = Column(Integer, ForeignKey("genres.id", ondelete="SET NULL"), nullable=True)

    favorite_genre = relationship("Genre", back_populates="fans")

    # Связь многие-ко-многим с фильмами через ассоциативную таблицу favorites
    favorite_movies = relationship(
        "Movie",
        secondary="favorites",
        back_populates="favorited_by"
    )
