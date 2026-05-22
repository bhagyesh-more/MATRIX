from pydantic import BaseModel
from typing import Optional

class ProductCreate(BaseModel):
    title: str
    slug: str
    summary: Optional[str]
    description: Optional[str]
    status: str = 'draft'
    published: bool = False

class ProductResponse(BaseModel):
    id: str
    title: str
    slug: str
    summary: Optional[str]
    description: Optional[str]
    status: str
    published: bool

    class Config:
        orm_mode = True
