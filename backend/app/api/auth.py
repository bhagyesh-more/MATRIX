from fastapi import APIRouter, Depends, HTTPException, status, Body
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.schemas import LoginRequest, TokenPayload, TokenRefreshResponse
from app.auth.deps import get_db
from app.users.repository import UserRepository
from app.core.security import verify_password, create_access_token, create_refresh_token, verify_token

router = APIRouter(tags=['auth'])

@router.post('/login', response_model=TokenPayload)
async def login(data: LoginRequest, db: AsyncSession = Depends(get_db)):
    repo = UserRepository(db)
    user = await repo.get_by_email(data.email)
    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid credentials')

    access_token = create_access_token(user.id)
    refresh_token = create_refresh_token(user.id)
    return {'access_token': access_token, 'refresh_token': refresh_token}

@router.post('/refresh', response_model=TokenRefreshResponse)
async def refresh_token(refresh_token: str = Body(...)):
    try:
        user_id = verify_token(refresh_token, refresh=True)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid refresh token')
    access_token = create_access_token(user_id)
    refresh_token = create_refresh_token(user_id)
    return {'access_token': access_token, 'refresh_token': refresh_token}

@router.post('/logout')
async def logout():
    return {'message': 'Logout completed'}
