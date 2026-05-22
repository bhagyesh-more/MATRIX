from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.analytics.models import AnalyticsEvent
from app.database.session import get_db
from app.auth.deps import get_current_admin
from sqlalchemy import select

router = APIRouter(tags=['analytics'])

@router.get('/')
async def analytics_summary(db: AsyncSession = Depends(get_db), admin=Depends(get_current_admin)):
    result = await db.execute(select(AnalyticsEvent.event_type).distinct())
    return {'events': [row[0] for row in result.all()]}
