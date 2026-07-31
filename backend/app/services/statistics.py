from sqlalchemy.ext.asyncio import AsyncSession

from app.models import StatisticsDaily
from app.repositories import StatisticsRepository
from app.services.base import BaseService


class StatisticsService(BaseService[StatisticsDaily]):
    resource_name = "StatisticsDaily"

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(StatisticsRepository(session))
