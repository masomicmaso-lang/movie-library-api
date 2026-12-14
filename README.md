# API библиотеки фильмов

REST API на FastAPI для каталога фильмов с JWT-аутентификацией и списком избранного.

## Запуск проекта
1. Установите зависимости: `pip install -r requirements.txt`
2. Создайте файл `.env` с параметрами `DATABASE_URL` и `SECRET_KEY`
3. Запустите сервер: `uvicorn app.main:app --reload`
4. Документация Swagger: `http://127.0.0`

## Тесты
`pytest -v`
