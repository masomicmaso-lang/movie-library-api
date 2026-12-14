from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import get_password_hash, verify_password

class UserCRUD:
    @staticmethod
    def create_user(
        db: Session,
        email: str,
        password: str,
        first_name: str,
        last_name: str,
        favorite_genre_id: int | None = None
    ) -> User:
        hashed_password = get_password_hash(password)
        db_user = User(
            email=email,
            hashed_password=hashed_password,
            first_name=first_name,
            last_name=last_name,
            favorite_genre_id=favorite_genre_id
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

    @staticmethod
    def get_user_by_email(db: Session, email: str) -> User | None:
        return db.query(User).filter(User.email == email).first()

    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> User | None:
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def update_user(db: Session, user_id: int, **fields) -> User | None:
        db_user = UserCRUD.get_user_by_id(db, user_id)
        if not db_user:
            return None

        # Обновляем только те поля, которые реально передали в запросе
        for key, value in fields.items():
            if value is not None and hasattr(db_user, key):
                setattr(db_user, key, value)

        db.commit()
        db.refresh(db_user)
        return db_user

    @staticmethod
    def change_password(db: Session, user_id: int, new_hashed_password: str) -> User | None:
        db_user = UserCRUD.get_user_by_id(db, user_id)
        if not db_user:
            return None

        db_user.hashed_password = new_hashed_password
        db.commit()
        db.refresh(db_user)
        return db_user

    @staticmethod
    def authenticate_user(db: Session, email: str, password: str) -> User | None:
        user = UserCRUD.get_user_by_email(db, email)
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user
