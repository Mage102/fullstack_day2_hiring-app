from sqlalchemy.orm import Session

from app.models.job import Job


class JobRepository:
    @staticmethod
    def create(db: Session, job: Job) -> Job:
        db.add(job)
        db.flush()
        return job

    @staticmethod
    def get_by_id(db: Session, job_id: int) -> Job | None:
        return db.query(Job).filter(Job.id == job_id).first()

    @staticmethod
    def list(db: Session, skip: int, limit: int) -> list[Job]:
        return db.query(Job).offset(skip).limit(limit).all()

    @staticmethod
    def delete(db: Session, job: Job) -> None:
        db.delete(job)
