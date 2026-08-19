from fastapi import APIRouter, Depends
from app.schemas.user import UserCreate
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.services.security import hash_password

router = APIRouter(
    prefix = "/auth",
    tags = ["Authentication"]
)

@router.post("/register")
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(User.email == user.email).first()

    if existing_user:
        return {"error": "Email already exists"}

    new_user = User(
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User created successfully",
        "email": new_user.email
    }