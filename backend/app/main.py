from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, status
from sqlalchemy import text

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.error_handlers import register_exception_handlers
from app.core.logging import configure_logging
from app.core.middleware import RequestContextMiddleware
from app.core.redis import check_redis_connection, close_redis_connection
from app.db.session import async_session_factory, engine
from app.schemas.response import ApiResponse, ComponentsHealth, HealthStatus

configure_logging(settings.LOG_LEVEL)


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    yield
    await close_redis_connection()
    await engine.dispose()


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.app_version,
    description="Backend infrastructure for Tomsk regional media analytics.",
    debug=settings.DEBUG,
    lifespan=lifespan,
)
app.add_middleware(RequestContextMiddleware)
register_exception_handlers(app)
app.include_router(api_router)


@app.get(
    "/",
    summary="API information",
    description="Returns the service name and version.",
    response_model=ApiResponse[dict[str, str]],
    status_code=status.HTTP_200_OK,
    tags=["system"],
)
async def root() -> dict[str, object]:
    return {
        "success": True,
        "message": "API is running",
        "data": {"name": settings.APP_NAME, "version": settings.app_version},
        "errors": [],
    }


@app.get(
    "/health",
    summary="Application health",
    description="Checks that the FastAPI process is responding.",
    response_model=ApiResponse[HealthStatus],
    status_code=status.HTTP_200_OK,
    tags=["health"],
)
async def health() -> dict[str, object]:
    return {
        "success": True,
        "message": "Application is healthy",
        "data": {"status": "healthy"},
        "errors": [],
    }


async def _database_is_healthy() -> bool:
    try:
        async with async_session_factory() as session:
            await session.execute(text("SELECT 1"))
        return True
    except Exception:
        return False


async def _redis_is_healthy() -> bool:
    try:
        return await check_redis_connection()
    except Exception:
        return False


@app.get(
    "/health/db",
    summary="Database health",
    description="Executes a lightweight query against PostgreSQL.",
    response_model=ApiResponse[HealthStatus],
    status_code=status.HTTP_200_OK,
    tags=["health"],
)
async def database_health() -> dict[str, object]:
    healthy = await _database_is_healthy()
    return {
        "success": healthy,
        "message": "Database is healthy" if healthy else "Database is unavailable",
        "data": {"status": "healthy" if healthy else "unhealthy"},
        "errors": []
        if healthy
        else [
            {"code": "database_unavailable", "message": "PostgreSQL connection failed"}
        ],
    }


@app.get(
    "/health/redis",
    summary="Redis health",
    description="Executes PING against Redis.",
    response_model=ApiResponse[HealthStatus],
    status_code=status.HTTP_200_OK,
    tags=["health"],
)
async def redis_health() -> dict[str, object]:
    healthy = await _redis_is_healthy()
    return {
        "success": healthy,
        "message": "Redis is healthy" if healthy else "Redis is unavailable",
        "data": {"status": "healthy" if healthy else "unhealthy"},
        "errors": []
        if healthy
        else [{"code": "redis_unavailable", "message": "Redis connection failed"}],
    }


@app.get(
    "/health/all",
    summary="Aggregate infrastructure health",
    description="Checks FastAPI, PostgreSQL, and Redis in one request.",
    response_model=ApiResponse[ComponentsHealth],
    status_code=status.HTTP_200_OK,
    tags=["health"],
)
async def aggregate_health() -> dict[str, object]:
    database_ok = await _database_is_healthy()
    redis_ok = await _redis_is_healthy()
    healthy = database_ok and redis_ok
    return {
        "success": healthy,
        "message": "All components are healthy"
        if healthy
        else "Some components are unavailable",
        "data": {
            "api": "healthy",
            "database": "healthy" if database_ok else "unhealthy",
            "redis": "healthy" if redis_ok else "unhealthy",
        },
        "errors": [],
    }
