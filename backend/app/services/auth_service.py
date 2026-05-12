from sqlalchemy.orm import Session

from app.core.security import create_access_token, get_password_hash, verify_password
from app.models.user import User


class AuthService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create_user(self, email: str, password: str, full_name: str) -> User:
        user = User(
            email=email,
            full_name=full_name,
            hashed_password=get_password_hash(password),
        )
        self.db.add(user)
        self.db.flush()
        return user

    def authenticate(self, email: str, password: str) -> str | None:
        user = self.db.query(User).filter(User.email == email).first()
        if not user or not verify_password(password, user.hashed_password):
            return None
        return create_access_token(subject=user.email)
