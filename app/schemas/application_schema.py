from pydantic import BaseModel
from typing import Optional


class ApplicationCreate(BaseModel):
    user_id: int
    job_id: int


class ApplicationUpdate(BaseModel):
    status: str


class ApplicationResponse(BaseModel):
    id: int
    user_id: int
    job_id: int
    status: str

    class Config:
        from_attributes = True
