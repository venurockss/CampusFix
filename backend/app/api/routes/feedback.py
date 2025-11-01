from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db_session
from app.db import models
from app.schemas.feedback import FeedbackCreate, FeedbackOut


router = APIRouter()


@router.post("/", response_model=FeedbackOut)
def create_feedback(
    feedback_in: FeedbackCreate,
    db: Session = Depends(get_db_session),
    current_user: models.User = Depends(get_current_user),
):
    fb = models.Feedback(user_id=current_user.id, message=feedback_in.message, rating=feedback_in.rating)
    db.add(fb)
    db.commit()
    db.refresh(fb)
    return fb


@router.get("/", response_model=list[FeedbackOut])
def list_my_feedback(
    db: Session = Depends(get_db_session),
    current_user: models.User = Depends(get_current_user),
):
    return db.query(models.Feedback).filter(models.Feedback.user_id == current_user.id).all()



