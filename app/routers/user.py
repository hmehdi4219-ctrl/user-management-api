from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal

from app.crud import user as crud_user
from app.schemas import user as user_schema

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/users", response_model=user_schema.UserResponse)
def create_user(user: user_schema.UserCreate, db: Session = Depends(get_db)):
    return crud_user.create_user(db, user)

@router.get("/users", response_model=list[user_schema.UserResponse])
def read_users(db: Session = Depends(get_db)):
    return crud_user.get_users(db)
