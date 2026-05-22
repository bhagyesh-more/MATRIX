from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class ApplicationCreate(BaseModel):
    career_id: str
    candidate_name: str
    candidate_email: EmailStr
    resume_url: Optional[str]
    cover_letter: Optional[str]

class ApplicationResponse(BaseModel):
    id: str
    career_id: str
    candidate_name: str
    candidate_email: EmailStr
    resume_url: Optional[str]
    cover_letter: Optional[str]
    status: str
    submitted_at: datetime

    class Config:
        orm_mode = True
