# from datetime import timedelta
# from fastapi import APIRouter, Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordRequestForm
# from sqlalchemy.orm import Session

# from app.db.session import get_db
# from app.db import models
# from app.schemas.user import UserCreate, UserOut
# from app.core.security import hash_password, verify_password, create_access_token
# from app.core.config import settings


# router = APIRouter()


# @router.post("/signup", response_model=UserOut)
# def signup(user_in: UserCreate, db: Session = Depends(get_db)):
#     existing = db.query(models.User).filter(models.User.email == user_in.email).first()
#     if existing:
#         raise HTTPException(status_code=400, detail="Email already registered")
#     user = models.User(
#         email=user_in.email,
#         full_name=user_in.full_name,
#         hashed_password=hash_password(user_in.password),
#         role=user_in.role or "student",
#     )
#     db.add(user)
#     db.commit()
#     db.refresh(user)
#     return user


# @router.post("/login")
# def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
#     user = db.query(models.User).filter(models.User.email == form_data.username).first()
#     if not user or not verify_password(form_data.password, user.hashed_password):
#         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect email or password")
#     access_token = create_access_token(subject=user.email, expires_delta=timedelta(minutes=settings.access_token_expire_minutes))
#     return {"access_token": access_token, "token_type": "bearer", "user": {"id": user.id, "email": user.email, "role": user.role, "full_name": user.full_name}}





from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.db.session import get_db
from app.db import models
from app.schemas.user import UserCreate, UserOut
from app.core.security import hash_password, verify_password, create_access_token
from app.core.config import settings

router = APIRouter()


# ---------------- SIGNUP ----------------
@router.post("/signup", response_model=UserOut)
def signup(user_in: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.email == user_in.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    user = models.User(
        email=user_in.email,
        full_name=user_in.full_name,
        hashed_password=hash_password(user_in.password),
        role=user_in.role or "student",
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


# ---------------- LOGIN ----------------
class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/login")
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == login_data.email).first()

    if not user or not verify_password(login_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect email or password")

    access_token = create_access_token(
        subject=user.email,
        expires_delta=timedelta(minutes=settings.access_token_expire_minutes)
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "role": user.role,
            "full_name": user.full_name
        }
    }
