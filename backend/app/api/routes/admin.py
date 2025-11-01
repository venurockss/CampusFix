from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.api.deps import get_db_session, require_roles
from app.db import models


router = APIRouter()


@router.get("/analytics")
def analytics(
    db: Session = Depends(get_db_session),
    _: models.User = Depends(require_roles("admin")),
):
    total_users = db.query(func.count(models.User.id)).scalar() or 0
    total_issues = db.query(func.count(models.Issue.id)).scalar() or 0
    resolved_issues = (
        db.query(func.count(models.Issue.id)).filter(models.Issue.status == "resolved").scalar() or 0
    )
    open_issues = (
        db.query(func.count(models.Issue.id)).filter(models.Issue.status == "open").scalar() or 0
    )
    return {
        "total_users": total_users,
        "total_issues": total_issues,
        "resolved_issues": resolved_issues,
        "open_issues": open_issues,
    }


@router.post("/assign/{issue_id}/{technician_id}")
def assign_issue(
    issue_id: int,
    technician_id: int,
    db: Session = Depends(get_db_session),
    _: models.User = Depends(require_roles("admin")),
):
    issue = db.query(models.Issue).filter(models.Issue.id == issue_id).first()
    tech = db.query(models.User).filter(models.User.id == technician_id, models.User.role == "technician").first()
    if not issue or not tech:
        return {"ok": False, "message": "Issue or technician not found"}
    issue.assignee_id = tech.id
    db.add(issue)
    db.commit()
    return {"ok": True}



