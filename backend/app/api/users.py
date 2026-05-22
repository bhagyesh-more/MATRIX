from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.deps import get_current_user, get_db
from app.users.repository import UserRepository
from app.users.schemas import UserResponse

router = APIRouter(tags=['users'])

@router.get('/me', response_model=UserResponse)
async def get_me(current_user=Depends(get_current_user)):
    return current_user

@router.get('/', response_model=list[UserResponse])
async def list_users(db: AsyncSession = Depends(get_db), current_user=Depends(get_current_user)):
    if current_user.role not in ['Super Admin', 'Admin']:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Insufficient privileges')
    return await UserRepository(db).list()
