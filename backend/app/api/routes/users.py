from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db_session, require_roles
from app.db import models
from app.schemas.user import UserOut, UserUpdate
# from prisma import Prisma


router = APIRouter()

# db = Prisma()

# @router.post("/user", response_model=UserOut)
# async def create_user(name: str, email: str):
#     user = await db.user.create(data={"name": name, "email": email})
#     return {"message": "User created successfully",user:user}


@router.get("/me", response_model=UserOut)
def read_me(current_user: models.User = Depends(get_current_user)):
    return current_user


@router.get("/", response_model=list[UserOut])
def list_users(
    db: Session = Depends(get_db_session),
    _: models.User = Depends(require_roles("admin")),
):
    return db.query(models.User).all()


@router.patch("/{user_id}", response_model=UserOut)
def update_user(
    user_id: int,
    user_in: UserUpdate,
    db: Session = Depends(get_db_session),
    _: models.User = Depends(require_roles("admin")),
):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    for field, value in user_in.model_dump(exclude_unset=True).items():
        setattr(user, field, value)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user



