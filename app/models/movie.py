from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.database import Base


class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(Text, nullable=True)
    trailer = Column(String, nullable=True)
    year = Column(Integer, nullable=False)
    rating = Column(Float, nullable=True)

    genre_id = Column(Integer, ForeignKey("genres.id", ondelete="RESTRICT"), nullable=False)
    director_id = Column(Integer, ForeignKey("directors.id", ondelete="RESTRICT"), nullable=False)

    genre = relationship("Genre", back_populates="movies")
    director = relationship("Director", back_populates="movies")

    favorited_by = relationship(
        "User",
        secondary="favorites",
        back_populates="favorite_movies"
    )
