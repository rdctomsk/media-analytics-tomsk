from datetime import datetime
from uuid import UUID

from pydantic import Field

from app.schemas.common import SchemaBase


class MentionCreate(SchemaBase):
    post_id: UUID
    mentioned_channel: str = Field(min_length=1, max_length=500)
    mention_type: str = Field(min_length=1, max_length=50)


class MentionUpdate(SchemaBase):
    post_id: UUID | None = None
    mentioned_channel: str | None = Field(
        default=None,
        min_length=1,
        max_length=500,
    )
    mention_type: str | None = Field(default=None, min_length=1, max_length=50)


class MentionEntity(MentionCreate):
    id: UUID
    created_at: datetime


class MentionResponse(MentionEntity):
    pass
