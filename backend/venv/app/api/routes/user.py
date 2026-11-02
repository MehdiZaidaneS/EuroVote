

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from crud.user import create_user, get_users, get_user
from schemas.user import UserCreate, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])


from core.database import get_db


@router.post("/", response_model=UserResponse)
def add_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = create_user(db, user.name)
    if new_user is None:
        raise HTTPException(
            status_code=409,
            detail="Username already exists"
        )
    return new_user


@router.get("/", response_model=list[UserResponse])
def read_users(db: Session = Depends(get_db)):
    return get_users(db)


@router.get("/{user_id}", response_model=UserResponse)
def read_user(user_id: str, db: Session = Depends(get_db)):

    user = get_user(db, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user