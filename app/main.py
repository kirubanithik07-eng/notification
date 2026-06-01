from fastapi import FastAPI

from app.database import Base, engine

from app.routes import (
    auth,
    jobs,
    worker,
    monitor,
    logs
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Distributed Job Queue System"
)

app.include_router(auth.router)
app.include_router(jobs.router)
app.include_router(worker.router)
app.include_router(monitor.router)
app.include_router(logs.router)

@app.get("/")
def home():
    return {
        "message": "Job Queue System Running"
    }