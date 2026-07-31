from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import BaseEntity

if TYPE_CHECKING:
    from app.models.post import Post


class Mention(BaseEntity):
    __tablename__ = "mentions"

    post_id: Mapped[UUID] = mapped_column(
        PGUUID(as_uuid=True),
        ForeignKey("posts.id", ondelete="CASCADE"),
        index=True,
    )
    mentioned_channel: Mapped[str] = mapped_column(String(500), index=True)
    mention_type: Mapped[str] = mapped_column(String(50), index=True)

    post: Mapped["Post"] = relationship(back_populates="mentions")
