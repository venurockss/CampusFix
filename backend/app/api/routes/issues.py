from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db_session, require_roles
from app.db import models
from app.schemas.issue import IssueCreate, IssueOut, IssueUpdate


router = APIRouter()


@router.post("/", response_model=IssueOut)
def create_issue(
    issue_in: IssueCreate,
    db: Session = Depends(get_db_session),
    current_user: models.User = Depends(get_current_user),
):
    issue = models.Issue(
        title=issue_in.title,
        description=issue_in.description,
        category=issue_in.category,
        location=issue_in.location,
        reporter_id=current_user.id,
        assignee_id=issue_in.assignee_id,
    )
    db.add(issue)
    db.commit()
    db.refresh(issue)
    return issue


@router.get("/", response_model=list[IssueOut])
def list_my_issues(
    db: Session = Depends(get_db_session),
    current_user: models.User = Depends(get_current_user),
):
    if current_user.role == "admin":
        return db.query(models.Issue).all()
    if current_user.role == "technician":
        return db.query(models.Issue).filter(models.Issue.assignee_id == current_user.id).all()
    return db.query(models.Issue).filter(models.Issue.reporter_id == current_user.id).all()


@router.get("/{issue_id}", response_model=IssueOut)
def get_issue(issue_id: int, db: Session = Depends(get_db_session), current_user: models.User = Depends(get_current_user)):
    issue = db.query(models.Issue).filter(models.Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    if current_user.role not in {"admin"} and issue.reporter_id != current_user.id and issue.assignee_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not permitted")
    return issue


@router.patch("/{issue_id}", response_model=IssueOut)
def update_issue(
    issue_id: int,
    issue_in: IssueUpdate,
    db: Session = Depends(get_db_session),
    current_user: models.User = Depends(get_current_user),
):
    issue = db.query(models.Issue).filter(models.Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    # permissions: admin or reporter (edit content) or technician (status/assignee)
    updates = issue_in.model_dump(exclude_unset=True)
    if current_user.role == "student":
        # student can only edit content on their own issue
        if issue.reporter_id != current_user.id:
            raise HTTPException(status_code=403, detail="Not permitted")
        for key in ["title", "description", "category", "location"]:
            if key in updates:
                setattr(issue, key, updates[key])
    elif current_user.role == "technician":
        # technician can change status and set assignee to self
        for key in ["status", "assignee_id"]:
            if key in updates:
                setattr(issue, key, updates[key])
    else:
        # admin can update anything
        for field, value in updates.items():
            setattr(issue, field, value)
    issue.updated_at = datetime.utcnow()
    db.add(issue)
    db.commit()
    db.refresh(issue)
    return issue


@router.delete("/{issue_id}")
def delete_issue(
    issue_id: int,
    db: Session = Depends(get_db_session),
    _: models.User = Depends(require_roles("admin")),
):
    issue = db.query(models.Issue).filter(models.Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    db.delete(issue)
    db.commit()
    return {"ok": True}



