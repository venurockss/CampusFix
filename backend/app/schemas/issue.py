from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class IssueBase(BaseModel):
    title: str
    description: str
    category: Optional[str] = None
    location: Optional[str] = None


class IssueCreate(IssueBase):
    assignee_id: Optional[int] = None


class IssueUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    location: Optional[str] = None
    status: Optional[str] = None
    assignee_id: Optional[int] = None


class IssueOut(IssueBase):
    id: int
    status: str
    reporter_id: int
    assignee_id: Optional[int]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True



