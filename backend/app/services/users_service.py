import hashlib
import os
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.exceptions import AppException, DatabaseException, NotFoundException
from app.models.user import User
from app.repositories.users_repository import UserRepository
from app.schemas import UserCreate
from app.services.roles_service import RoleService


def _hash_password(password: str) -> str:
    # Προσωρινός fallback με stdlib pbkdf2; αν έχετε passlib/argon2/pwdlib στο venv, προτίμησέ το.
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return f"{salt.hex()}${digest.hex()}"


class UserService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.repo = UserRepository(db)
        self.role_service = RoleService(db)

    def get_user_or_raise(self, user_id: int) -> User:
        user = self.repo.get_by_id(user_id)
        if user is None:
            raise NotFoundException(f"User with id={user_id} not found")
        return user

    def list_users(self) -> list[User]:
        return self.repo.list_all()

    def create_user(self, payload: UserCreate) -> User:
        normalized_email = payload.email.strip().lower()

        if self.repo.get_by_email(normalized_email) is not None:
            raise AppException(f"User with email '{normalized_email}' already exists")

        # Διασταυρούμενος έλεγχος ρόλου πριν το INSERT
        self.role_service.get_role_or_raise(payload.role_id)

        password_hash = _hash_password(payload.password)

        try:
            user = self.repo.create(
                email=normalized_email,
                password_hash=password_hash,
                role_id=payload.role_id,
            )
            self.db.commit()
            self.db.refresh(user)
            return user
        except SQLAlchemyError as exc:
            self.db.rollback()
            raise DatabaseException("Failed to create user") from exc