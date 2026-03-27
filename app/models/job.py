from sqlalchemy import Column, Integer, String, Text, Numeric
from sqlalchemy.orm import relationship

from app.models.base import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    description = Column(Text, nullable=False)
    salary = Column(Numeric(12, 2), nullable=True)
    company_id = Column(Integer, nullable=False, index=True)

    applications = relationship("Application", back_populates="job", cascade="all, delete-orphan")
