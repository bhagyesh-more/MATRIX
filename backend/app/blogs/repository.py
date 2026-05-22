from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.blogs.models import BlogPost

class BlogRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def list(self) -> list[BlogPost]:
        result = await self.db.execute(select(BlogPost).where(BlogPost.published == True).order_by(BlogPost.created_at.desc()))
        return result.scalars().all()

    async def get(self, blog_id: str) -> BlogPost | None:
        result = await self.db.execute(select(BlogPost).where(BlogPost.id == blog_id))
        return result.scalars().first()

    async def create(self, blog_data: dict) -> BlogPost:
        blog = BlogPost(**blog_data)
        self.db.add(blog)
        await self.db.commit()
        await self.db.refresh(blog)
        return blog
