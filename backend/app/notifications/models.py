import uuid
from sqlalchemy import Column, String, Text, Boolean, DateTime
from datetime import datetime
from app.database.base import Base

class Notification(Base):
    __tablename__ = 'notifications'

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    message = Column(Text, nullable=True)
    type = Column(String, nullable=False, default='info')
    read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
