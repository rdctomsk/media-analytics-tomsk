from redis.asyncio import Redis

from app.core.config import settings

redis_client: Redis = Redis.from_url(
    settings.REDIS_URL,
    encoding="utf-8",
    decode_responses=True,
)


async def check_redis_connection() -> bool:
    return bool(await redis_client.ping())


async def close_redis_connection() -> None:
    await redis_client.aclose()
