"""Create initial media analytics schema.

Revision ID: 0001
Revises:
"""

from collections.abc import Sequence

import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from alembic import op

revision: str = "0001"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "platforms",
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("type", sa.String(length=50), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_platforms_name", "platforms", ["name"], unique=True)
    op.create_index("ix_platforms_type", "platforms", ["type"], unique=False)

    op.create_table(
        "channels",
        sa.Column("platform_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("external_id", sa.String(length=255), nullable=False),
        sa.Column("title", sa.String(length=500), nullable=False),
        sa.Column("url", sa.String(length=2048), nullable=True),
        sa.Column("city", sa.String(length=100), nullable=True),
        sa.Column("country", sa.String(length=100), nullable=True),
        sa.Column("language", sa.String(length=20), nullable=True),
        sa.Column("category", sa.String(length=100), nullable=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(
            ["platform_id"],
            ["platforms.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "platform_id",
            "external_id",
            name="uq_channels_platform_external_id",
        ),
    )
    op.create_index("ix_channels_city", "channels", ["city"], unique=False)
    op.create_index(
        "ix_channels_platform_id",
        "channels",
        ["platform_id"],
        unique=False,
    )
    op.create_index("ix_channels_title", "channels", ["title"], unique=False)

    op.create_table(
        "posts",
        sa.Column("channel_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("external_id", sa.String(), nullable=False),
        sa.Column("published_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("text", sa.Text(), nullable=True),
        sa.Column("views", sa.BigInteger(), nullable=False),
        sa.Column("comments", sa.BigInteger(), nullable=False),
        sa.Column("reposts", sa.BigInteger(), nullable=False),
        sa.Column("reactions", sa.BigInteger(), nullable=False),
        sa.Column(
            "attachments",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
        ),
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(
            ["channel_id"],
            ["channels.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "channel_id",
            "external_id",
            name="uq_posts_channel_external_id",
        ),
    )
    op.create_index("ix_posts_channel_id", "posts", ["channel_id"], unique=False)
    op.create_index("ix_posts_external_id", "posts", ["external_id"], unique=False)
    op.create_index(
        "ix_posts_published_at",
        "posts",
        ["published_at"],
        unique=False,
    )

    op.create_table(
        "statistics_daily",
        sa.Column("channel_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("subscribers", sa.BigInteger(), nullable=False),
        sa.Column("views", sa.BigInteger(), nullable=False),
        sa.Column("posts", sa.Integer(), nullable=False),
        sa.Column("engagement", sa.Numeric(precision=12, scale=4), nullable=False),
        sa.Column("growth", sa.Numeric(precision=12, scale=4), nullable=False),
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.ForeignKeyConstraint(
            ["channel_id"],
            ["channels.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "channel_id",
            "date",
            name="uq_statistics_daily_channel_date",
        ),
    )
    op.create_index(
        "ix_statistics_daily_channel_id",
        "statistics_daily",
        ["channel_id"],
        unique=False,
    )
    op.create_index(
        "ix_statistics_daily_date",
        "statistics_daily",
        ["date"],
        unique=False,
    )

    op.create_table(
        "mentions",
        sa.Column("post_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("mentioned_channel", sa.String(length=500), nullable=False),
        sa.Column("mention_type", sa.String(length=50), nullable=False),
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["post_id"], ["posts.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "ix_mentions_mention_type",
        "mentions",
        ["mention_type"],
        unique=False,
    )
    op.create_index(
        "ix_mentions_mentioned_channel",
        "mentions",
        ["mentioned_channel"],
        unique=False,
    )
    op.create_index("ix_mentions_post_id", "mentions", ["post_id"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_mentions_post_id", table_name="mentions")
    op.drop_index("ix_mentions_mentioned_channel", table_name="mentions")
    op.drop_index("ix_mentions_mention_type", table_name="mentions")
    op.drop_table("mentions")
    op.drop_index("ix_statistics_daily_date", table_name="statistics_daily")
    op.drop_index(
        "ix_statistics_daily_channel_id",
        table_name="statistics_daily",
    )
    op.drop_table("statistics_daily")
    op.drop_index("ix_posts_published_at", table_name="posts")
    op.drop_index("ix_posts_external_id", table_name="posts")
    op.drop_index("ix_posts_channel_id", table_name="posts")
    op.drop_table("posts")
    op.drop_index("ix_channels_title", table_name="channels")
    op.drop_index("ix_channels_platform_id", table_name="channels")
    op.drop_index("ix_channels_city", table_name="channels")
    op.drop_table("channels")
    op.drop_index("ix_platforms_type", table_name="platforms")
    op.drop_index("ix_platforms_name", table_name="platforms")
    op.drop_table("platforms")
