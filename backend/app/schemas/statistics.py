import datetime as dt
from decimal import Decimal
from uuid import UUID

from pydantic import Field

from app.schemas.common import SchemaBase


class StatisticsDailyCreate(SchemaBase):
    channel_id: UUID
    date: dt.date
    subscribers: int = Field(default=0, ge=0)
    views: int = Field(default=0, ge=0)
    posts: int = Field(default=0, ge=0)
    engagement: Decimal = Field(default=Decimal("0"), ge=0)
    growth: Decimal = Decimal("0")


class StatisticsDailyUpdate(SchemaBase):
    channel_id: UUID | None = None
    date: dt.date | None = None
    subscribers: int | None = Field(default=None, ge=0)
    views: int | None = Field(default=None, ge=0)
    posts: int | None = Field(default=None, ge=0)
    engagement: Decimal | None = Field(default=None, ge=0)
    growth: Decimal | None = None


class StatisticsDailyEntity(StatisticsDailyCreate):
    id: UUID


class StatisticsDailyResponse(StatisticsDailyEntity):
    pass
