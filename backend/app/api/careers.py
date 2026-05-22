from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.ext.asyncio import AsyncSession

from app.careers.repository import CareerRepository
from app.careers.schemas import CareerCreate, CareerResponse
from app.auth.deps import get_db, get_current_admin

router = APIRouter(tags=['careers'])

@router.get('/', response_model=list[CareerResponse])
async def list_careers(db: AsyncSession = Depends(get_db)):
    return await CareerRepository(db).list()

@router.post('/', response_model=CareerResponse)
async def create_career(
    title: str = Form(...),
    department: str = Form(...),
    location: str = Form(...),
    description: str = Form(None),
    status: str = Form('open'),
    remote: bool = Form(True),
    admin=Depends(get_current_admin),
    db: AsyncSession = Depends(get_db)
):
    payload = {
        'title': title,
        'department': department,
        'location': location,
        'description': description,
        'status': status,
        'remote': remote
    }
    return await CareerRepository(db).create(payload)
