from typing import TYPE_CHECKING

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import BaseEntity

if TYPE_CHECKING:
    from app.models.channel import Channel


class Platform(BaseEntity):
    __tablename__ = "platforms"

    name: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    type: Mapped[str] = mapped_column(String(50), index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    channels: Mapped[list["Channel"]] = relationship(
        back_populates="platform",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
