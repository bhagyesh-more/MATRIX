from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.products.repository import ProductRepository
from app.products.schemas import ProductCreate, ProductResponse
from app.auth.deps import get_db, get_current_admin

router = APIRouter(tags=['products'])

@router.get('/', response_model=list[ProductResponse])
async def list_products(db: AsyncSession = Depends(get_db)):
    return await ProductRepository(db).list()

@router.post('/', response_model=ProductResponse)
async def create_product(data: ProductCreate, db: AsyncSession = Depends(get_db), admin=Depends(get_current_admin)):
    return await ProductRepository(db).create(data.model_dump())
