from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class FeedbackCreate(BaseModel):
    message: str
    rating: Optional[int] = None


class FeedbackOut(BaseModel):
    id: int
    user_id: int
    message: str
    rating: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True



