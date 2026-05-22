from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.applications.repository import ApplicationRepository
from app.applications.schemas import ApplicationCreate, ApplicationResponse
from app.auth.deps import get_db, get_current_admin

router = APIRouter(tags=['applications'])

@router.get('/', response_model=list[ApplicationResponse])
async def list_applications(db: AsyncSession = Depends(get_db), admin=Depends(get_current_admin)):
    return await ApplicationRepository(db).list()

@router.post('/', response_model=ApplicationResponse)
async def submit_application(data: ApplicationCreate, db: AsyncSession = Depends(get_db)):
    return await ApplicationRepository(db).create(data.model_dump())
