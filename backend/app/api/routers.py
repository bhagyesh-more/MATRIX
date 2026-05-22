from fastapi import APIRouter

from app.api import auth as auth_router
from app.api import users as users_router
from app.api import products as products_router
from app.api import blogs as blogs_router
from app.api import careers as careers_router
from app.api import applications as applications_router
from app.api import analytics as analytics_router
from app.api import notifications as notifications_router
from app.api import admin as admin_router
from app.api import ai as ai_router

api_router = APIRouter()
api_router.include_router(auth_router.router, prefix='/auth')
api_router.include_router(users_router.router, prefix='/users')
api_router.include_router(products_router.router, prefix='/products')
api_router.include_router(blogs_router.router, prefix='/blogs')
api_router.include_router(careers_router.router, prefix='/careers')
api_router.include_router(applications_router.router, prefix='/applications')
api_router.include_router(analytics_router.router, prefix='/analytics')
api_router.include_router(notifications_router.router, prefix='/notifications')
api_router.include_router(admin_router.router, prefix='/admin')
api_router.include_router(ai_router.router, prefix='/ai')
