from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db_session, require_roles
from app.db import models
from app.schemas.notification import NotificationCreate, NotificationOut


router = APIRouter()


@router.post("/", response_model=NotificationOut)
def create_notification(
    notification_in: NotificationCreate,
    db: Session = Depends(get_db_session),
    _: models.User = Depends(require_roles("admin")),
):
    user = db.query(models.User).filter(models.User.id == notification_in.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    notif = models.Notification(
        user_id=notification_in.user_id,
        title=notification_in.title,
        body=notification_in.body,
    )
    db.add(notif)
    db.commit()
    db.refresh(notif)
    return notif


@router.get("/", response_model=list[NotificationOut])
def list_my_notifications(
    db: Session = Depends(get_db_session),
    current_user: models.User = Depends(get_current_user),
):
    return db.query(models.Notification).filter(models.Notification.user_id == current_user.id).all()


@router.post("/{notification_id}/read")
def mark_notification_read(
    notification_id: int,
    db: Session = Depends(get_db_session),
    current_user: models.User = Depends(get_current_user),
):
    notif = db.query(models.Notification).filter(models.Notification.id == notification_id).first()
    if not notif or notif.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Notification not found")
    notif.is_read = True
    db.add(notif)
    db.commit()
    return {"ok": True}



