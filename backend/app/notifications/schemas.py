from pydantic import BaseModel
from datetime import datetime

class NotificationResponse(BaseModel):
    id: str
    title: str
    message: str | None
    type: str
    read: bool
    created_at: datetime

    class Config:
        orm_mode = True
