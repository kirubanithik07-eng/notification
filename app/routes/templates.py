from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.template import Template
from app.schemas.template import TemplateCreate

from app.utils.auth_bearer import JWTBearer

router = APIRouter(
    prefix="/templates",
    tags=["Templates"]
)

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

@router.post(
    "/",
    dependencies=[Depends(JWTBearer())]
)
def create_template(data: TemplateCreate):

    db = SessionLocal()

    template = Template(
        title=data.title,
        body=data.body,
        notification_type=data.notification_type
    )

    db.add(template)

    db.commit()

    return {
        "message": "Template created"
    }

@router.get(
    "/",
    dependencies=[Depends(JWTBearer())]
)
def get_templates():

    db = SessionLocal()

    return db.query(Template).all()