from fastapi import FastAPI
from app.database import engine, Base, SessionLocal
from app.models import Genre, Director, Movie
from app.api.endpoints import auth, users, movies, genres, directors, favorites

# Создаем все таблицы в базе при старте
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API библиотеки фильмов",
    description="REST API для каталога фильмов с JWT-авторизацией и списком избранного.",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(movies.router)
app.include_router(genres.router)
app.include_router(directors.router)
app.include_router(favorites.router)

def init_test_data():
    # Заполняем базу начальными записями, если она пока пустая
    db = SessionLocal()
    try:
        if db.query(Genre).count() == 0:
            g1 = Genre(name="Фантастика")
            g2 = Genre(name="Драма")
            g3 = Genre(name="Боевик")
            db.add_all([g1, g2, g3])
            db.commit()

            d1 = Director(name="Кристофер Нолан")
            d2 = Director(name="Дени Вильнёв")
            db.add_all([d1, d2])
            db.commit()

            m1 = Movie(
                title="Начало",
                description="Профессиональный вор внедряется в сны людей.",
                trailer="https://youtube.com",
                year=2010,
                rating=8.8,
                genre_id=g1.id,
                director_id=d1.id
            )
            m2 = Movie(
                title="Дюна: Часть вторая",
                description="Продолжение истории Пола Атрейдеса на Арракисе.",
                trailer="https://youtube.com",
                year=2024,
                rating=8.5,
                genre_id=g1.id,
                director_id=d2.id
            )
            db.add_all([m1, m2])
            db.commit()
    finally:
        db.close()

init_test_data()

@app.get("/", tags=["Главная"])
def root():
    return {"message": "API библиотеки фильмов работает. Документация: /docs"}
