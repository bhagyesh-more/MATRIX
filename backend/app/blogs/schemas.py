from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class BlogCreate(BaseModel):
    title: str
    slug: str
    excerpt: Optional[str]
    content: Optional[str]
    category: str
    tags: Optional[str]
    published: bool = False

class BlogResponse(BaseModel):
    id: str
    title: str
    slug: str
    excerpt: Optional[str]
    category: str
    tags: Optional[str]
    published: bool
    created_at: datetime

    class Config:
        orm_mode = True
