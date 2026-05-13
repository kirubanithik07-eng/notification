from sqlalchemy import Column, Integer, String
from app.database import Base

class Template(Base):
    __tablename__ = "templates"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    body = Column(String)
    notification_type = Column(String)