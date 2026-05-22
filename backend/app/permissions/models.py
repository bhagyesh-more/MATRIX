from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from app.database.base import Base

class Permission(Base):
    __tablename__ = 'permissions'

    id = Column(String, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(String, nullable=True)

    roles = relationship('Role', secondary='role_permissions', back_populates='permissions')
