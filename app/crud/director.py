from sqlalchemy.orm import Session
from app.models.director import Director

class DirectorCRUD:
    @staticmethod
    def get_director(db: Session, director_id: int) -> Director | None:
        return db.query(Director).filter(Director.id == director_id).first()

    @staticmethod
    def get_all_directors(db: Session) -> list[Director]:
        return db.query(Director).all()
