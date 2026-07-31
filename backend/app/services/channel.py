from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Channel
from app.repositories import ChannelRepository
from app.services.base import BaseService


class ChannelService(BaseService[Channel]):
    resource_name = "Channel"

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(ChannelRepository(session))
