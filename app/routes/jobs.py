from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db
from app.models.job import Job
from app.models.logs import AuditLog
from app.schemas.job import JobCreate
from app.dependencies import get_current_user

router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"]
)

# Create Job
@router.post("/")
def create_job(
    data: JobCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):

    job = Job(
        job_name=data.job_name,
        payload=data.payload,
        priority=data.priority,
        scheduled_time=data.scheduled_time,
        max_retry=data.max_retry,
        status="PENDING",
        created_by=current_user["id"]
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    return {
        "message": "Job Created",
        "job_id": job.id
    }


# Get All Jobs
@router.get("/")
def get_jobs(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return db.query(Job).all()

# Scheduled Jobs
@router.get("/scheduled")
def scheduled_jobs(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):

    jobs = db.query(Job).filter(
        Job.scheduled_time != None
    ).all()

    return jobs

# Get Job By ID
@router.get("/{job_id}")
def get_job(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return db.query(Job).filter(
        Job.id == job_id
    ).first()


# Cancel Job
@router.patch("/{job_id}/cancel")
def cancel_job(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        return {"message": "Job Not Found"}

    job.status = "CANCELLED"

    db.commit()

    return {
        "message": "Job Cancelled"
    }


# Retry Job
@router.post("/{job_id}/retry")
def retry_job(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        return {"message": "Job Not Found"}

    job.status = "RETRYING"

    job.scheduled_time = datetime.utcnow()

    db.commit()

    return {
        "message": "Job Retry Started"
    }





# Job History
@router.get("/{job_id}/history")
def job_history(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):

    logs = db.query(AuditLog).filter(
        AuditLog.job_id == job_id
    ).all()

    return logs
