from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CareerCreate(BaseModel):
    title: str
    department: str
    location: str
    description: Optional[str]
    status: str = 'open'
    remote: bool = True

class CareerResponse(BaseModel):
    id: str
    title: str
    department: str
    location: str
    description: Optional[str]
    status: str
    remote: bool
    posted_at: datetime

    class Config:
        orm_mode = True
