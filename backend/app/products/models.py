import uuid
from sqlalchemy import Column, String, Text, Boolean
from app.database.base import Base

class Product(Base):
    __tablename__ = 'products'

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    slug = Column(String, unique=True, nullable=False)
    summary = Column(Text, nullable=True)
    description = Column(Text, nullable=True)
    status = Column(String, nullable=False, default='draft')
    published = Column(Boolean, default=False)
