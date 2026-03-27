from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.job_schema import JobCreate, JobResponse, JobUpdate
from app.services.job_service import create_job, delete_job, get_job, list_jobs, update_job


router = APIRouter(prefix="/jobs", tags=["Jobs"])


@router.post("/", response_model=JobResponse, status_code=201)
def create(job_in: JobCreate, db: Session = Depends(get_db)):
    return create_job(db, job_in)


@router.get("/{job_id}", response_model=JobResponse)
def get(job_id: int, db: Session = Depends(get_db)):
    return get_job(db, job_id)


@router.get("/", response_model=list[JobResponse])
def list(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return list_jobs(db, skip, limit)


@router.put("/{job_id}", response_model=JobResponse)
def update(job_id: int, job_in: JobUpdate, db: Session = Depends(get_db)):
    return update_job(db, job_id, job_in)


@router.delete("/{job_id}", status_code=204)
def delete(job_id: int, db: Session = Depends(get_db)):
    delete_job(db, job_id)
