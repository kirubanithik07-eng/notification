
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime
import asyncio

from app.database import get_db
from app.models.worker import Worker
from app.models.job import Job
from app.services.job_service import process_job
from app.dependencies import get_current_user

router = APIRouter(
    prefix="/worker",
    tags=["Worker APIs"]
)


# Process Next Job
@router.post("/process-next")
async def process_next_job(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):

    job = db.query(Job).filter(
        Job.status.in_(["PENDING", "RETRYING"]),
        Job.scheduled_time <= datetime.utcnow()
    ).order_by(
        Job.priority.desc()
    ).with_for_update(skip_locked=True).first()

    if not job:
        return {
            "message": "No Jobs Available"
        }

    job.status = "QUEUED"

    db.commit()

    asyncio.create_task(
        process_job(job, db)
    )

    return {
        "message": "Job Processing Started",
        "job_id": job.id
    }


# Worker Heartbeat
@router.post("/heartbeat")
def worker_heartbeat(
    worker_name: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):

    worker = db.query(Worker).filter(
        Worker.worker_name == worker_name
    ).first()

    if worker:

        worker.last_heartbeat = datetime.utcnow()

    else:

        worker = Worker(
            worker_name=worker_name,
            status="ACTIVE"
        )

        db.add(worker)

    db.commit()

    return {
        "message": "Heartbeat Updated"
    }
