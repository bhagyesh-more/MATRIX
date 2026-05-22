from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.auth.deps import get_current_admin, get_db

router = APIRouter(tags=['admin'])

@router.get('/status')
async def admin_status(db: AsyncSession = Depends(get_db), admin=Depends(get_current_admin)):
    return {'status': 'admin console available', 'user': admin.email}
