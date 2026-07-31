from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import BigInteger, Date, ForeignKey, Integer, Numeric, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import BaseEntity

if TYPE_CHECKING:
    from app.models.channel import Channel


class StatisticsDaily(BaseEntity):
    __tablename__ = "statistics_daily"
    __table_args__ = (
        UniqueConstraint(
            "channel_id",
            "date",
            name="uq_statistics_daily_channel_date",
        ),
    )

    channel_id: Mapped[UUID] = mapped_column(
        PGUUID(as_uuid=True),
        ForeignKey("channels.id", ondelete="CASCADE"),
        index=True,
    )
    date: Mapped[date] = mapped_column(Date, index=True)
    subscribers: Mapped[int] = mapped_column(BigInteger, default=0)
    views: Mapped[int] = mapped_column(BigInteger, default=0)
    posts: Mapped[int] = mapped_column(Integer, default=0)
    engagement: Mapped[Decimal] = mapped_column(Numeric(12, 4), default=0)
    growth: Mapped[Decimal] = mapped_column(Numeric(12, 4), default=0)

    channel: Mapped["Channel"] = relationship(back_populates="statistics")
