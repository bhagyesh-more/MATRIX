from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.careers.models import Career

class CareerRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def list(self) -> list[Career]:
        result = await self.db.execute(select(Career).where(Career.status == 'open').order_by(Career.posted_at.desc()))
        return result.scalars().all()

    async def get(self, career_id: str) -> Career | None:
        result = await self.db.execute(select(Career).where(Career.id == career_id))
        return result.scalars().first()

    async def create(self, career_data: dict) -> Career:
        career = Career(**career_data)
        self.db.add(career)
        await self.db.commit()
        await self.db.refresh(career)
        return career
