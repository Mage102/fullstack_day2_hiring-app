from sqlalchemy.orm import Session

from app.exceptions.custom_exceptions import JobNotFoundException
from app.models.job import Job
from app.repositories.job_repository import JobRepository
from app.schemas.job_schema import JobCreate, JobUpdate


def create_job(db: Session, job_in: JobCreate) -> Job:
    job = Job(
        title=job_in.title,
        description=job_in.description,
        salary=job_in.salary,
        company_id=job_in.company_id,
    )
    try:
        JobRepository.create(db, job)
        db.commit()
        db.refresh(job)
        return job
    except Exception:
        db.rollback()
        raise


def get_job(db: Session, job_id: int) -> Job:
    job = JobRepository.get_by_id(db, job_id)
    if not job:
        raise JobNotFoundException()
    return job


def list_jobs(db: Session, skip: int, limit: int) -> list[Job]:
    return JobRepository.list(db, skip, limit)


def update_job(db: Session, job_id: int, job_in: JobUpdate) -> Job:
    job = JobRepository.get_by_id(db, job_id)
    if not job:
        raise JobNotFoundException()

    if job_in.title is not None:
        job.title = job_in.title
    if job_in.description is not None:
        job.description = job_in.description
    if job_in.salary is not None:
        job.salary = job_in.salary
    if job_in.company_id is not None:
        job.company_id = job_in.company_id

    try:
        db.commit()
        db.refresh(job)
        return job
    except Exception:
        db.rollback()
        raise


def delete_job(db: Session, job_id: int) -> None:
    job = JobRepository.get_by_id(db, job_id)
    if not job:
        raise JobNotFoundException()

    try:
        JobRepository.delete(db, job)
        db.commit()
    except Exception:
        db.rollback()
        raise
