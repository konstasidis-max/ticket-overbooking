from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, user_id: int) -> User | None:
        stmt = select(User).where(User.id == user_id)
        return self.db.scalar(stmt)

    def get_by_email(self, email: str) -> User | None:
        normalized_email = email.strip().lower()
        stmt = select(User).where(User.email == normalized_email)
        return self.db.scalar(stmt)

    def list_all(self) -> list[User]:
        stmt = select(User).order_by(User.id)
        return list(self.db.scalars(stmt).all())

    def create(
        self,
        email: str,
        password_hash: str,
        role_id: int,
    ) -> User:
        user = User(
            email=email.strip().lower(),
            password_hash=password_hash,
            role_id=role_id,
        )
        self.db.add(user)
        self.db.flush()
        return user