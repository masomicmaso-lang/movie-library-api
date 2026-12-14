from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import UserCreate, UserLogin, TokenPair, TokenRefresh
from app.services.auth import register_new_user, login_user, refresh_tokens

router = APIRouter(prefix="/auth", tags=["Аутентификация"])

@router.post("/register", response_model=TokenPair, status_code=status.HTTP_201_CREATED, summary="Регистрация")
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    return register_new_user(db, user_data)

@router.post("/login", response_model=TokenPair, summary="Вход в систему")
def login(credentials: UserLogin, db: Session = Depends(get_db)):
    return login_user(db, credentials.email, credentials.password)

@router.put("/refresh", response_model=TokenPair, summary="Обновление токенов")
def refresh(token_data: TokenRefresh, db: Session = Depends(get_db)):
    return refresh_tokens(db, token_data.refresh_token)
