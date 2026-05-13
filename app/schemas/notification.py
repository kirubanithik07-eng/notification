from pydantic import BaseModel
from datetime import datetime

class NotificationCreate(BaseModel):
    template_id: int
    recipient: str
    scheduled_time: datetime