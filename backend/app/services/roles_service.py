from __future__ import annotations

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException
from app.models.role import Role
from app.repositories.roles_repository import RoleRepository


class RoleService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.role_repo = RoleRepository(db)

    def get_role_or_raise(self, role_id: int) -> Role:
        role = self.role_repo.get_by_id(role_id)
        if role is None:
            raise NotFoundException(f"Role with id {role_id} not found")
        return role

    def get_by_name_or_raise(self, name: str) -> Role:
        normalized_name = name.strip().lower()
        role = self.role_repo.get_by_name(normalized_name)
        if role is None:
            raise NotFoundException(f"Role '{normalized_name}' not found")
        return role

    def list_roles(self) -> list[Role]:
        return self.role_repo.list_all()

    def create_role(self, name: str, description: str | None = None) -> Role:
        normalized_name = name.strip().lower()
        existing = self.role_repo.get_by_name(normalized_name)
        if existing is not None:
            raise ValueError(f"Role '{normalized_name}' already exists")

        try:
            role = self.role_repo.create(name=normalized_name, description=description)
            self.db.commit()
        except IntegrityError:
            self.db.rollback()
            raise ValueError(f"Role '{normalized_name}' already exists")

        self.db.refresh(role)
        return role