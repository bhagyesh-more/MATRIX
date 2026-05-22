import uuid
from sqlalchemy import Column, String, Text, Boolean, DateTime
from datetime import datetime
from app.database.base import Base

class Career(Base):
    __tablename__ = 'careers'

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    department = Column(String, nullable=False)
    location = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String, nullable=False, default='open')
    posted_at = Column(DateTime, default=datetime.utcnow)
    remote = Column(Boolean, default=True)
