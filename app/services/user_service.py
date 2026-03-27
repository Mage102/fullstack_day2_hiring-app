from passlib.context import CryptContext
from sqlalchemy.orm import Session

from app.exceptions.custom_exceptions import (
    DuplicateEmailException,
    UserNotFoundException,
    InvalidRoleException,
)
from app.models.user import User, UserRole
from app.repositories.user_repository import UserRepository
from app.schemas.user_schema import UserCreate, UserUpdate


_pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def _hash_password(password: str) -> str:
    return _pwd_context.hash(password)


def create_user(db: Session, user_in: UserCreate) -> User:
    existing = UserRepository.get_by_email(db, user_in.email)
    if existing:
        raise DuplicateEmailException()

    try:
        role = UserRole(user_in.role)
    except ValueError as exc:
        raise InvalidRoleException() from exc

    user = User(
        name=user_in.name,
        email=user_in.email,
        role=role,
        hashed_password=_hash_password(user_in.password),
    )

    try:
        UserRepository.create(db, user)
        db.commit()
        db.refresh(user)
        return user
    except Exception:
        db.rollback()
        raise


def get_user(db: Session, user_id: int) -> User:
    user = UserRepository.get_by_id(db, user_id)
    if not user:
        raise UserNotFoundException()
    return user


def list_users(db: Session, skip: int, limit: int) -> list[User]:
    return UserRepository.list(db, skip, limit)


def update_user(db: Session, user_id: int, user_in: UserUpdate) -> User:
    user = UserRepository.get_by_id(db, user_id)
    if not user:
        raise UserNotFoundException()

    if user_in.email and user_in.email != user.email:
        existing = UserRepository.get_by_email(db, user_in.email)
        if existing:
            raise DuplicateEmailException()
        user.email = user_in.email

    if user_in.name:
        user.name = user_in.name

    if user_in.role:
        try:
            user.role = UserRole(user_in.role)
        except ValueError as exc:
            raise InvalidRoleException() from exc

    if user_in.password:
        user.hashed_password = _hash_password(user_in.password)

    try:
        db.commit()
        db.refresh(user)
        return user
    except Exception:
        db.rollback()
        raise


def delete_user(db: Session, user_id: int) -> None:
    user = UserRepository.get_by_id(db, user_id)
    if not user:
        raise UserNotFoundException()

    try:
        UserRepository.delete(db, user)
        db.commit()
    except Exception:
        db.rollback()
        raise
