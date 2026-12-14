from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.director import DirectorRead
from app.crud.director import DirectorCRUD

router = APIRouter(prefix="/directors", tags=["Режиссеры"])

@router.get("", response_model=list[DirectorRead], summary="Все режиссеры")
def get_directors(db: Session = Depends(get_db)):
    return DirectorCRUD.get_all_directors(db)

@router.get("/{director_id}", response_model=DirectorRead, summary="Режиссер по ID")
def get_director(director_id: int, db: Session = Depends(get_db)):
    director = DirectorCRUD.get_director(db, director_id)
    if not director:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Режиссер не найден")
    return director
