from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Platform
from app.repositories import PlatformRepository
from app.services.base import BaseService


class PlatformService(BaseService[Platform]):
    resource_name = "Platform"

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(PlatformRepository(session))
