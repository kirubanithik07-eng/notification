from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime

from app.database import SessionLocal
from app.models.notification import Notification

scheduler = BackgroundScheduler()


def process_notifications():
    db = SessionLocal()

    notifications = db.query(Notification).filter(
        Notification.status == "Pending"
    ).all()

    for n in notifications:

        if n.scheduled_time <= datetime.utcnow():

            try:
                print(f"Sending notification to {n.recipient}")

                n.status = "Sent"

            except Exception as e:
                n.status = "Failed"

        db.commit()

    db.close()


scheduler.add_job(
    process_notifications,
    "interval",
    seconds=10
)