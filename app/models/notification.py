from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database import Base

class Notification(Base):

    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)

    template_id = Column(Integer)

    recipient = Column(String)

    scheduled_time = Column(DateTime)

    status = Column(String, default="Pending")

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )