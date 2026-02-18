from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db import get_db
from models import User
from schemas.user_schema import UserResponse

router = APIRouter(tags=["get_user_by_user_id"])

@router.get("/get_user_by_user_id/{user_id}", response_model=UserResponse)
def get_user_by_user_id(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user
