from datetime import datetime
from uuid import UUID

from pydantic import Field

from app.schemas.common import SchemaBase


class PlatformCreate(SchemaBase):
    name: str = Field(min_length=1, max_length=100)
    type: str = Field(min_length=1, max_length=50)
    description: str | None = None


class PlatformUpdate(SchemaBase):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    type: str | None = Field(default=None, min_length=1, max_length=50)
    description: str | None = None


class PlatformEntity(PlatformCreate):
    id: UUID
    created_at: datetime


class PlatformResponse(PlatformEntity):
    pass
