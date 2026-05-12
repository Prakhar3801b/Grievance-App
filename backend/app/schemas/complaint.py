from datetime import datetime

from pydantic import BaseModel, Field


class ComplaintCreate(BaseModel):
    citizen_name: str = Field(min_length=2, max_length=255)
    citizen_contact: str = Field(min_length=5, max_length=255)
    subject: str = Field(min_length=3, max_length=255)
    description: str = Field(min_length=10)
    source: str = "mobile"
    latitude: float | None = None
    longitude: float | None = None


class ComplaintResponse(BaseModel):
    id: int
    citizen_name: str
    citizen_contact: str
    subject: str
    description: str
    category: str
    priority: str
    status: str
    route_department: str
    route_endpoint: str
    source: str
    latitude: float | None
    longitude: float | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ComplaintSummary(BaseModel):
    pending: int
    synced: int
    registered: int
