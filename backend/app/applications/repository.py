from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.applications.models import Application

class ApplicationRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def list(self) -> list[Application]:
        result = await self.db.execute(select(Application).order_by(Application.submitted_at.desc()))
        return result.scalars().all()

    async def create(self, payload: dict) -> Application:
        application = Application(**payload)
        self.db.add(application)
        await self.db.commit()
        await self.db.refresh(application)
        return application
