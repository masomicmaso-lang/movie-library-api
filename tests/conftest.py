import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app
from app.models import Genre, Director, Movie

# Изолированная БД в оперативной памяти для тестов
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()

    genre = Genre(name="Триллер")
    director = Director(name="Дэвид Финчер")
    db.add_all([genre, director])
    db.commit()

    movie1 = Movie(title="Бойцовский клуб", year=1999, rating=8.7, genre_id=genre.id, director_id=director.id)
    movie2 = Movie(title="Исчезнувшая", year=2014, rating=8.0, genre_id=genre.id, director_id=director.id)
    db.add_all([movie1, movie2])
    db.commit()

    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
