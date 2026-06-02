from datetime import datetime

from sqlalchemy import BigInteger, DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.constants import InputType, UserStatus
from app.db.base import Base


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id: Mapped[int | None] = mapped_column(BigInteger, unique=True, nullable=True, index=True)
    username: Mapped[str] = mapped_column(String(80), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    full_name: Mapped[str | None] = mapped_column(String(160))
    brand_name: Mapped[str | None] = mapped_column(String(160))
    industry: Mapped[str | None] = mapped_column(String(160))
    target_audience: Mapped[str | None] = mapped_column(String(255))
    default_language: Mapped[str | None] = mapped_column(String(40))
    default_platform: Mapped[str | None] = mapped_column(String(40))
    preferred_persona: Mapped[str | None] = mapped_column(String(80))
    default_goal: Mapped[str | None] = mapped_column(String(80))
    status: Mapped[str] = mapped_column(String(20), default=UserStatus.ACTIVE.value, index=True)
    activation_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    expiration_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), index=True)
    last_login_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    generations: Mapped[list["ContentGeneration"]] = relationship(back_populates="user")


class ContentGeneration(Base):
    __tablename__ = "content_generations"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    platform: Mapped[str] = mapped_column(String(40))
    language: Mapped[str] = mapped_column(String(40))
    goal: Mapped[str] = mapped_column(String(80))
    persona: Mapped[str] = mapped_column(String(80))
    input_type: Mapped[str] = mapped_column(String(20), default=InputType.TEXT.value)
    original_text: Mapped[str] = mapped_column(Text)
    generated_title: Mapped[str | None] = mapped_column(Text)
    generated_post: Mapped[str | None] = mapped_column(Text)
    generated_cta: Mapped[str | None] = mapped_column(Text)
    generated_hashtags: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    user: Mapped[User] = relationship(back_populates="generations")
    images: Mapped[list["ImageAsset"]] = relationship(back_populates="content_generation")


class ImageAsset(Base):
    __tablename__ = "image_assets"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    content_generation_id: Mapped[int | None] = mapped_column(
        ForeignKey("content_generations.id", ondelete="SET NULL"), nullable=True
    )
    original_file_path: Mapped[str] = mapped_column(String(500))
    processed_file_path: Mapped[str] = mapped_column(String(500))
    platform: Mapped[str] = mapped_column(String(40))
    format_name: Mapped[str] = mapped_column(String(80))
    width: Mapped[int] = mapped_column(Integer)
    height: Mapped[int] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    content_generation: Mapped[ContentGeneration | None] = relationship(back_populates="images")


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    actor_user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"))
    action: Mapped[str] = mapped_column(String(120), index=True)
    target_user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"))
    metadata_json: Mapped[dict | None] = mapped_column(JSONB)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class ApiUsage(Base):
    __tablename__ = "api_usage"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), index=True)
    provider: Mapped[str] = mapped_column(String(80))
    model: Mapped[str] = mapped_column(String(120))
    request_type: Mapped[str] = mapped_column(String(80))
    tokens_input: Mapped[int | None] = mapped_column(Integer)
    tokens_output: Mapped[int | None] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
