from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import Field, field_validator

from app.schemas.common import SchemaBase


class PostCreate(SchemaBase):
    channel_id: UUID
    external_id: str = Field(min_length=1, max_length=255)
    published_at: datetime
    text: str | None = None
    views: int = Field(default=0, ge=0)
    comments: int = Field(default=0, ge=0)
    reposts: int = Field(default=0, ge=0)
    reactions: int = Field(default=0, ge=0)
    attachments: list[dict[str, Any]] = Field(default_factory=list)

    @field_validator("published_at")
    @classmethod
    def published_at_must_be_aware(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("published_at must include a timezone")
        return value


class PostUpdate(SchemaBase):
    channel_id: UUID | None = None
    external_id: str | None = Field(default=None, min_length=1, max_length=255)
    published_at: datetime | None = None
    text: str | None = None
    views: int | None = Field(default=None, ge=0)
    comments: int | None = Field(default=None, ge=0)
    reposts: int | None = Field(default=None, ge=0)
    reactions: int | None = Field(default=None, ge=0)
    attachments: list[dict[str, Any]] | None = None

    @field_validator("published_at")
    @classmethod
    def published_at_must_be_aware(
        cls,
        value: datetime | None,
    ) -> datetime | None:
        if value is not None and (value.tzinfo is None or value.utcoffset() is None):
            raise ValueError("published_at must include a timezone")
        return value


class PostEntity(PostCreate):
    id: UUID
    created_at: datetime


class PostResponse(PostEntity):
    pass
