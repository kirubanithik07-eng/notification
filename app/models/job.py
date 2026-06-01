from sqlalchemy import Column, Integer, String, JSON, DateTime
from datetime import datetime
from app.database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True)
    job_name = Column(String)
    payload = Column(JSON)

    status = Column(String, default="PENDING")

    retry_count = Column(Integer, default=0)
    max_retry = Column(Integer, default=3)

    priority = Column(Integer, default=1)

    scheduled_time = Column(DateTime)

    created_by = Column(Integer)

    error_message = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)