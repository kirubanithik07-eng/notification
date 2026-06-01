from pydantic import BaseModel
from typing import Dict
from datetime import datetime

class JobCreate(BaseModel):
    job_name: str
    payload: Dict
    priority: int
    scheduled_time: datetime
    max_retry: int