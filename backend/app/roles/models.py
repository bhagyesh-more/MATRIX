from sqlalchemy import Column, String, Table, ForeignKey
from sqlalchemy.orm import relationship

from app.database.base import Base

role_permission_table = Table(
    'role_permissions',
    Base.metadata,
    Column('role_id', String, ForeignKey('roles.id'), primary_key=True),
    Column('permission_id', String, ForeignKey('permissions.id'), primary_key=True)
)

class Role(Base):
    __tablename__ = 'roles'

    id = Column(String, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(String, nullable=True)

    permissions = relationship('Permission', secondary=role_permission_table, back_populates='roles')
