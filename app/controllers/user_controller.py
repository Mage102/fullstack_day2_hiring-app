from typing import List
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.user_schema import UserCreate, UserResponse, UserUpdate
from app.schemas.application_schema import ApplicationResponse
from app.services.user_service import (
    create_user,
    delete_user,
    get_user,
    list_users,
    update_user,
)
from app.services.application_service import list_user_applications


router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/", response_model=UserResponse, status_code=201)
def create(user_in: UserCreate, db: Session = Depends(get_db)):
    return create_user(db, user_in)


@router.get("/{user_id}", response_model=UserResponse)
def get(user_id: int, db: Session = Depends(get_db)):
    return get_user(db, user_id)


@router.get("/", response_model=List[UserResponse])
def list(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return list_users(db, skip, limit)


@router.put("/{user_id}", response_model=UserResponse)
def update(user_id: int, user_in: UserUpdate, db: Session = Depends(get_db)):
    return update_user(db, user_id, user_in)


@router.get("/{user_id}/applications", response_model=List[ApplicationResponse])
def list_applications(
    user_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return list_user_applications(db, user_id, skip, limit)


@router.delete("/{user_id}", status_code=204)
def delete(user_id: int, db: Session = Depends(get_db)):
    delete_user(db, user_id)
