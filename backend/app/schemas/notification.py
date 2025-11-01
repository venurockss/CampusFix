from datetime import datetime
from pydantic import BaseModel


class NotificationCreate(BaseModel):
    title: str
    body: str
    user_id: int


class NotificationOut(BaseModel):
    id: int
    user_id: int
    title: str
    body: str
    is_read: bool
    created_at: datetime

    class Config:
        from_attributes = True



