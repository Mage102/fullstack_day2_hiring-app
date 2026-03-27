from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:
    @staticmethod
    def create(db: Session, user: User) -> User:
        db.add(user)
        db.flush()
        return user

    @staticmethod
    def get_by_id(db: Session, user_id: int) -> User | None:
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def get_by_email(db: Session, email: str) -> User | None:
        return db.query(User).filter(User.email == email).first()

    @staticmethod
    def list(db: Session, skip: int, limit: int) -> list[User]:
        return db.query(User).offset(skip).limit(limit).all()

    @staticmethod
    def delete(db: Session, user: User) -> None:
        db.delete(user)
