from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Platform
from app.repositories.base import BaseRepository


class PlatformRepository(BaseRepository[Platform]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, Platform)
