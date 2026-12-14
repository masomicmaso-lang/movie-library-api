from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.schemas.user import UserRead, UserUpdate, UserChangePassword
from app.schemas.movie import MovieRead
from app.crud.user import UserCRUD
from app.crud.favorite import FavoriteCRUD
from app.core.security import verify_password, get_password_hash
from app.api.dependencies import get_current_user

router = APIRouter(prefix="/users", tags=["Пользователи"])


@router.get("/me", response_model=UserRead, summary="Профиль текущего пользователя")
def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user


@router.patch("/me", response_model=UserRead, summary="Обновление профиля")
def update_current_user(
        user_update: UserUpdate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    return UserCRUD.update_user(
        db,
        current_user.id,
        first_name=user_update.first_name,
        last_name=user_update.last_name,
        favorite_genre_id=user_update.favorite_genre_id
    )


@router.put("/me/password", summary="Смена пароля")
def change_user_password(
        passwords: UserChangePassword,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    if not verify_password(passwords.old_password, current_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Старый пароль указан неверно"
        )

    new_hash = get_password_hash(passwords.new_password)
    UserCRUD.change_password(db, current_user.id, new_hash)
    return {"message": "Пароль успешно изменен"}


@router.get("/me/favorites", response_model=list[MovieRead], summary="Избранные фильмы пользователя")
def get_user_favorites(
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    return FavoriteCRUD.get_favorites(db, current_user.id)
