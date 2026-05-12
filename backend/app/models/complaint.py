from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String, Text

from app.core.database import Base


class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)
    citizen_name = Column(String(255), nullable=False)
    citizen_contact = Column(String(255), nullable=False)
    subject = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    category = Column(String(255), nullable=False, default="Uncategorized")
    priority = Column(String(50), nullable=False, default="medium")
    status = Column(String(50), nullable=False, default="registered")
    route_department = Column(String(255), nullable=False, default="General Administration")
    route_endpoint = Column(String(500), nullable=False)
    source = Column(String(50), nullable=False, default="mobile")
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)
