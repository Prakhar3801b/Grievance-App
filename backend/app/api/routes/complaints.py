from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.database import get_db
from app.models.user import User
from app.schemas.complaint import ComplaintCreate, ComplaintResponse, ComplaintSummary
from app.services.complaint_service import ComplaintService

router = APIRouter()


@router.post("/", response_model=ComplaintResponse)
def create_complaint(
    payload: ComplaintCreate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    return ComplaintService(db).create_complaint(payload)


@router.get("/", response_model=list[ComplaintResponse])
def list_complaints(
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    return ComplaintService(db).list_complaints()


@router.get("/summary", response_model=ComplaintSummary)
def complaint_summary(
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    return ComplaintService(db).summary()
