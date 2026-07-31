from datetime import datetime
from typing import TYPE_CHECKING, Any
from uuid import UUID

from sqlalchemy import (
    BigInteger,
    DateTime,
    ForeignKey,
    Text,
    UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import BaseEntity

if TYPE_CHECKING:
    from app.models.channel import Channel
    from app.models.mention import Mention


class Post(BaseEntity):
    __tablename__ = "posts"
    __table_args__ = (
        UniqueConstraint(
            "channel_id",
            "external_id",
            name="uq_posts_channel_external_id",
        ),
    )

    channel_id: Mapped[UUID] = mapped_column(
        PGUUID(as_uuid=True),
        ForeignKey("channels.id", ondelete="CASCADE"),
        index=True,
    )
    external_id: Mapped[str] = mapped_column(index=True)
    published_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        index=True,
    )
    text: Mapped[str | None] = mapped_column(Text, nullable=True)
    views: Mapped[int] = mapped_column(BigInteger, default=0)
    comments: Mapped[int] = mapped_column(BigInteger, default=0)
    reposts: Mapped[int] = mapped_column(BigInteger, default=0)
    reactions: Mapped[int] = mapped_column(BigInteger, default=0)
    attachments: Mapped[list[dict[str, Any]]] = mapped_column(
        JSONB,
        default=list,
    )

    channel: Mapped["Channel"] = relationship(back_populates="posts")
    mentions: Mapped[list["Mention"]] = relationship(
        back_populates="post",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
