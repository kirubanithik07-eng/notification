
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.job import Job
from app.models.worker import Worker
from app.dependencies import get_current_user

router = APIRouter(
    prefix="/monitor",
    tags=["Monitoring"]
)


# Queue Monitor
@router.get("/queue")
def queue_monitor(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):

    pending = db.query(Job).filter(
        Job.status == "PENDING"
    ).count()

    failed = db.query(Job).filter(
        Job.status == "FAILED"
    ).count()

    running = db.query(Job).filter(
        Job.status == "RUNNING"
    ).count()

    return {
        "pending": pending,
        "failed": failed,
        "running": running
    }


# Workers Monitor
@router.get("/workers")
def workers(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):

    return db.query(Worker).all()


# Monitoring Stats
@router.get("/stats")
def stats(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):

    total_jobs = db.query(Job).count()

    success_jobs = db.query(Job).filter(
        Job.status == "SUCCESS"
    ).count()

    failed_jobs = db.query(Job).filter(
        Job.status == "FAILED"
    ).count()

    retry_jobs = db.query(Job).filter(
        Job.status == "RETRYING"
    ).count()

    return {
        "total_jobs": total_jobs,
        "success_jobs": success_jobs,
        "failed_jobs": failed_jobs,
        "retry_jobs": retry_jobs
    }