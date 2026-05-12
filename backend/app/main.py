from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import auth, complaints, health
from app.core.config import settings
from app.core.database import Base, engine, session_scope
from app.models.user import User
from app.services.auth_service import AuthService


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)

    with session_scope() as session:
        existing = session.query(User).filter(User.email == "admin@gov.local").first()
        if not existing:
            service = AuthService(session)
            service.create_user(
                email="admin@gov.local",
                password="admin123",
                full_name="System Administrator",
            )
    yield


app = FastAPI(
    title="Grievance System API",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.backend_cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api/v1", tags=["health"])
app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(complaints.router, prefix="/api/v1/complaints", tags=["complaints"])
