from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base

class Worker(Base):
    __tablename__ = "workers"

    id = Column(Integer, primary_key=True)
    worker_name = Column(String)

    last_heartbeat = Column(DateTime, default=datetime.utcnow)

    status = Column(String, default="ACTIVE")