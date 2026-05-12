from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.complaint import Complaint
from app.schemas.complaint import ComplaintCreate, ComplaintSummary
from app.services.ml_service import MLService
from app.services.sync_service import SyncService


class ComplaintService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.ml_service = MLService()
        self.sync_service = SyncService()

    def create_complaint(self, payload: ComplaintCreate) -> Complaint:
        routing = self.ml_service.classify_and_route(payload.subject, payload.description)

        complaint = Complaint(
            citizen_name=payload.citizen_name,
            citizen_contact=payload.citizen_contact,
            subject=payload.subject,
            description=payload.description,
            category=routing.category,
            priority=routing.priority,
            status="registered",
            route_department=routing.department,
            route_endpoint=routing.endpoint,
            source=payload.source,
            latitude=payload.latitude,
            longitude=payload.longitude,
        )
        self.db.add(complaint)
        self.db.flush()

        self.sync_service.enqueue_for_dispatch(complaint.id)
        self.db.refresh(complaint)
        return complaint

    def list_complaints(self) -> list[Complaint]:
        return self.db.query(Complaint).order_by(Complaint.created_at.desc()).all()

    def summary(self) -> ComplaintSummary:
        total_registered = self.db.query(func.count(Complaint.id)).scalar() or 0
        return ComplaintSummary(
            pending=0,
            synced=total_registered,
            registered=total_registered,
        )
