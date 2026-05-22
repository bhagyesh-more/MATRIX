from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.products.models import Product

class ProductRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def list(self) -> list[Product]:
        result = await self.db.execute(select(Product).order_by(Product.title))
        return result.scalars().all()

    async def get(self, product_id: str) -> Product | None:
        result = await self.db.execute(select(Product).where(Product.id == product_id))
        return result.scalars().first()

    async def create(self, product_data: dict) -> Product:
        product = Product(**product_data)
        self.db.add(product)
        await self.db.commit()
        await self.db.refresh(product)
        return product
