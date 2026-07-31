from datetime import datetime
from uuid import UUID

from pydantic import Field

from app.schemas.common import SchemaBase


class ChannelCreate(SchemaBase):
    platform_id: UUID
    external_id: str = Field(min_length=1, max_length=255)
    title: str = Field(min_length=1, max_length=500)
    url: str | None = Field(default=None, max_length=2048)
    city: str | None = Field(default=None, max_length=100)
    country: str | None = Field(default=None, max_length=100)
    language: str | None = Field(default=None, max_length=20)
    category: str | None = Field(default=None, max_length=100)
    description: str | None = None
    is_active: bool = True


class ChannelUpdate(SchemaBase):
    platform_id: UUID | None = None
    external_id: str | None = Field(default=None, min_length=1, max_length=255)
    title: str | None = Field(default=None, min_length=1, max_length=500)
    url: str | None = Field(default=None, max_length=2048)
    city: str | None = Field(default=None, max_length=100)
    country: str | None = Field(default=None, max_length=100)
    language: str | None = Field(default=None, max_length=20)
    category: str | None = Field(default=None, max_length=100)
    description: str | None = None
    is_active: bool | None = None


class ChannelEntity(ChannelCreate):
    id: UUID
    created_at: datetime
    updated_at: datetime


class ChannelResponse(ChannelEntity):
    pass
