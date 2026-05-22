import uuid
from sqlalchemy import Column, String, Text, Boolean, DateTime
from datetime import datetime
from app.database.base import Base

class BlogPost(Base):
    __tablename__ = 'blogs'

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    slug = Column(String, unique=True, nullable=False)
    excerpt = Column(Text, nullable=True)
    content = Column(Text, nullable=True)
    category = Column(String, nullable=False)
    tags = Column(String, nullable=True)
    published = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
