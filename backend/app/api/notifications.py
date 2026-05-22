from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.notifications.models import Notification
from app.notifications.schemas import NotificationResponse
from app.database.session import get_db
from app.auth.deps import get_current_user

router = APIRouter(tags=['notifications'])

@router.get('/', response_model=list[NotificationResponse])
async def list_notifications(db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    result = await db.execute(select(Notification).order_by(Notification.created_at.desc()))
    return result.scalars().all()
