from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.role import Role


class RoleRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, role_id: int) -> Role | None:
        stmt = select(Role).where(Role.id == role_id)
        return self.db.scalar(stmt)

    def get_by_name(self, name: str) -> Role | None:
        normalized_name = name.strip()
        stmt = select(Role).where(Role.name == normalized_name)
        return self.db.scalar(stmt)

    def list_all(self) -> list[Role]:
        stmt = select(Role).order_by(Role.id.asc())
        return list(self.db.scalars(stmt).all())

    def create(self, name: str, description: str | None = None) -> Role:
        normalized_name = name.strip()
        normalized_description = description.strip() if description is not None else None
        if normalized_description == "":
            normalized_description = None

        role = Role(name=normalized_name, description=normalized_description)
        self.db.add(role)
        self.db.flush()
        return role