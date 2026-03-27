from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.application_schema import (
    ApplicationCreate,
    ApplicationResponse,
    ApplicationUpdate,
)
from app.services.application_service import (
    apply_for_job,
    delete_application,
    get_application,
    list_applications,
    update_application_status,
)


router = APIRouter(prefix="/applications", tags=["Applications"])


@router.post("/", response_model=ApplicationResponse, status_code=201)
def create(application_in: ApplicationCreate, db: Session = Depends(get_db)):
    return apply_for_job(db, application_in)


@router.get("/{application_id}", response_model=ApplicationResponse)
def get(application_id: int, db: Session = Depends(get_db)):
    return get_application(db, application_id)


@router.get("/", response_model=list[ApplicationResponse])
def list(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return list_applications(db, skip, limit)


@router.put("/{application_id}", response_model=ApplicationResponse)
def update(
    application_id: int,
    application_in: ApplicationUpdate,
    db: Session = Depends(get_db),
):
    return update_application_status(db, application_id, application_in)


@router.delete("/{application_id}", status_code=204)
def delete(application_id: int, db: Session = Depends(get_db)):
    delete_application(db, application_id)
