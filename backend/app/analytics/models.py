import uuid
from sqlalchemy import Column, String, Integer, DateTime
from datetime import datetime
from app.database.base import Base

class AnalyticsEvent(Base):
    __tablename__ = 'analytics'

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    event_type = Column(String, nullable=False)
    source = Column(String, nullable=False)
    metadata = Column(String, nullable=True)
    value = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
