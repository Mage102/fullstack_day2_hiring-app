
from typing import List
from sqlalchemy.orm import Session

from app.models.application import Application


class ApplicationRepository:
    @staticmethod
    def create(db: Session, application: Application) -> Application:
        db.add(application)
        db.flush()
        return application

    @staticmethod
    def get_by_id(db: Session, application_id: int) -> Application | None:
        return db.query(Application).filter(Application.id == application_id).first()

    @staticmethod
    def get_by_user_and_job(db: Session, user_id: int, job_id: int) -> Application | None:
        return (
            db.query(Application)
            .filter(Application.user_id == user_id, Application.job_id == job_id)
            .first()
        )

    @staticmethod
    def list(db: Session, skip: int, limit: int) -> List[Application]:
        return db.query(Application).offset(skip).limit(limit).all()

    @staticmethod
    def list_by_user(db: Session, user_id: int, skip: int, limit: int) -> List[Application]:
        return (
            db.query(Application)
            .filter(Application.user_id == user_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    @staticmethod
    def delete(db: Session, application: Application) -> None:
        db.delete(application)
