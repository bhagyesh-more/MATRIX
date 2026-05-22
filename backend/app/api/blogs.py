from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.blogs.repository import BlogRepository
from app.blogs.schemas import BlogCreate, BlogResponse
from app.auth.deps import get_db, get_current_admin

router = APIRouter(tags=['blogs'])

@router.get('/', response_model=list[BlogResponse])
async def list_blogs(db: AsyncSession = Depends(get_db)):
    return await BlogRepository(db).list()

@router.post('/', response_model=BlogResponse)
async def create_blog(data: BlogCreate, db: AsyncSession = Depends(get_db), admin=Depends(get_current_admin)):
    return await BlogRepository(db).create(data.model_dump())
