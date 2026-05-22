import uuid
from sqlalchemy import Column, String, Text, DateTime
from datetime import datetime
from app.database.base import Base

class Application(Base):
    __tablename__ = 'applications'

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    career_id = Column(String, nullable=False)
    candidate_name = Column(String, nullable=False)
    candidate_email = Column(String, nullable=False)
    resume_url = Column(String, nullable=True)
    cover_letter = Column(Text, nullable=True)
    status = Column(String, nullable=False, default='submitted')
    submitted_at = Column(DateTime, default=datetime.utcnow)
