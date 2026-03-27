from sqlalchemy.orm import Session

from app.exceptions.custom_exceptions import (
    ApplicationNotFoundException,
    DuplicateApplicationException,
    InvalidStatusTransitionException,
    JobNotFoundException,
    UserNotFoundException,
)
from app.models.application import Application, ApplicationStatus
from app.repositories.application_repository import ApplicationRepository
from app.repositories.job_repository import JobRepository
from app.repositories.user_repository import UserRepository
from app.schemas.application_schema import ApplicationCreate, ApplicationUpdate


def apply_for_job(db: Session, application_in: ApplicationCreate) -> Application:
    user = UserRepository.get_by_id(db, application_in.user_id)
    if not user:
        raise UserNotFoundException()

    job = JobRepository.get_by_id(db, application_in.job_id)
    if not job:
        raise JobNotFoundException()

    existing = ApplicationRepository.get_by_user_and_job(
        db, application_in.user_id, application_in.job_id
    )
    if existing:
        raise DuplicateApplicationException()

    application = Application(
        user_id=application_in.user_id,
        job_id=application_in.job_id,
        status=ApplicationStatus.applied,
    )

    try:
        ApplicationRepository.create(db, application)
        db.commit()
        db.refresh(application)
        return application
    except Exception:
        db.rollback()
        raise


def get_application(db: Session, application_id: int) -> Application:
    application = ApplicationRepository.get_by_id(db, application_id)
    if not application:
        raise ApplicationNotFoundException()
    return application


def list_applications(db: Session, skip: int, limit: int) -> list[Application]:
    return ApplicationRepository.list(db, skip, limit)


def list_user_applications(db: Session, user_id: int, skip: int, limit: int) -> list[Application]:
    user = UserRepository.get_by_id(db, user_id)
    if not user:
        raise UserNotFoundException()
    return ApplicationRepository.list_by_user(db, user_id, skip, limit)


def update_application_status(
    db: Session, application_id: int, application_in: ApplicationUpdate
) -> Application:
    application = ApplicationRepository.get_by_id(db, application_id)
    if not application:
        raise ApplicationNotFoundException()

    try:
        new_status = ApplicationStatus(application_in.status)
    except ValueError as exc:
        raise InvalidStatusTransitionException() from exc

    if not _is_valid_transition(application.status, new_status):
        raise InvalidStatusTransitionException()

    application.status = new_status

    try:
        db.commit()
        db.refresh(application)
        return application
    except Exception:
        db.rollback()
        raise


def delete_application(db: Session, application_id: int) -> None:
    application = ApplicationRepository.get_by_id(db, application_id)
    if not application:
        raise ApplicationNotFoundException()

    try:
        ApplicationRepository.delete(db, application)
        db.commit()
    except Exception:
        db.rollback()
        raise


def _is_valid_transition(
    current: ApplicationStatus, new: ApplicationStatus
) -> bool:
    if current == new:
        return True
    allowed = {
        ApplicationStatus.applied: {ApplicationStatus.shortlisted, ApplicationStatus.rejected},
        ApplicationStatus.shortlisted: {ApplicationStatus.rejected},
        ApplicationStatus.rejected: set(),
    }
    return new in allowed.get(current, set())
