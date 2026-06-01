import asyncio

from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.models.job import Job
from app.models.logs import AuditLog

async def process_job(job: Job, db: Session):

    try:
        job.status = "RUNNING"
        db.commit()

        await asyncio.sleep(5)

        # Simulate success/failure
        import random

        if random.randint(0, 1):
            raise Exception("Job Failed")

        job.status = "SUCCESS"

        db.add(AuditLog(
            job_id=job.id,
            action="SUCCESS",
            message="Job completed successfully"
        ))

    except Exception as e:

        job.retry_count += 1

        if job.retry_count <= job.max_retry:

            job.status = "RETRYING"

            retry_delay = 30 * job.retry_count

            job.scheduled_time = (
                datetime.utcnow() +
                timedelta(seconds=retry_delay)
            )

        else:
            job.status = "FAILED"
            job.error_message = str(e)

        db.add(AuditLog(
            job_id=job.id,
            action="FAILED",
            message=str(e)
        ))

    db.commit()