from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException
from app.models.role import Role
from app.repositories.roles_repositories import RoleRepository


class RoleService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.role_repo = RoleRepository(db)

    def get_role_or_raise(self, role_id: int) -> Role:
        role = self.role_repo.get_by_id(role_id)  # εδώ καλεί το Role.id == role_id
        if role is None:
            raise NotFoundException(role_id)
        return role