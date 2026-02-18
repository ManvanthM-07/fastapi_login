from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from db import get_db
from models import User
from schemas.user_schema import UserResponse

router = APIRouter(tags=["get_all_user"])

@router.get("/get_all_user", response_model=List[UserResponse])
def get_all_user(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return users
