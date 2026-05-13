from fastapi import FastAPI

from app.database import Base, engine

from app.routes.auth import router as auth_router
from app.routes.templates import router as template_router
from app.routes.notifications import router as notification_router

from app.services.scheduler import scheduler

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Notification Scheduling API"
)

app.include_router(auth_router)
app.include_router(template_router)
app.include_router(notification_router)

scheduler.start()

@app.get("/")
def home():
    return {"message": "API Running"}