from fastapi import APIRouter, HTTPException
from datetime import datetime

from app.database import SessionLocal
from app.models.notification import Notification
from app.schemas.notification import NotificationCreate

router = APIRouter(
    prefix="/notifications",
    tags=["Notifications"]
)

@router.post("/schedule")
def schedule_notification(
    data: NotificationCreate
):

    if data.scheduled_time < datetime.utcnow():

        raise HTTPException(
            status_code=400,
            detail="Cannot schedule in the past"
        )

    db = SessionLocal()

    notification = Notification(
        template_id=data.template_id,
        recipient=data.recipient,
        scheduled_time=data.scheduled_time
    )

    db.add(notification)
    db.commit()

    return {
        "message": "Notification scheduled"
    }

@router.get("/my")
def get_notifications():

    db = SessionLocal()

    return db.query(Notification).all()

@router.patch("/{id}/cancel")
def cancel_notification(id: int):

    db = SessionLocal()

    notification = db.query(Notification).filter(
        Notification.id == id
    ).first()

    if not notification:

        raise HTTPException(
            status_code=404,
            detail="Notification not found"
        )

    notification.status = "Cancelled"

    db.commit()

    return {
        "message": "Notification cancelled"
    }