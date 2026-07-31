from fastapi import APIRouter

from app.api.v1.routes import channels, platforms, posts, statistics

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(platforms.router)
api_router.include_router(channels.router)
api_router.include_router(posts.router)
api_router.include_router(statistics.router)
