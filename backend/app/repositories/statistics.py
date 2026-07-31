from sqlalchemy.ext.asyncio import AsyncSession

from app.models import StatisticsDaily
from app.repositories.base import BaseRepository


class StatisticsRepository(BaseRepository[StatisticsDaily]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, StatisticsDaily)
