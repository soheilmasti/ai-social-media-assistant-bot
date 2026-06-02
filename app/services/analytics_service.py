from datetime import UTC, datetime

from sqlalchemy import extract, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.constants import UserStatus
from app.db.models import ContentGeneration, ImageAsset, User


async def get_admin_stats(session: AsyncSession) -> dict[str, int]:
    now = datetime.now(UTC)
    total_users = await session.scalar(select(func.count(User.id)))
    active_users = await session.scalar(select(func.count(User.id)).where(User.status == UserStatus.ACTIVE.value))
    expired_users = await session.scalar(select(func.count(User.id)).where(User.status == UserStatus.EXPIRED.value))
    suspended_users = await session.scalar(select(func.count(User.id)).where(User.status == UserStatus.SUSPENDED.value))
    total_generations = await session.scalar(select(func.count(ContentGeneration.id)))
    total_images = await session.scalar(select(func.count(ImageAsset.id)))
    generations_today = await session.scalar(
        select(func.count(ContentGeneration.id))
        .where(extract("year", ContentGeneration.created_at) == now.year)
        .where(extract("month", ContentGeneration.created_at) == now.month)
        .where(extract("day", ContentGeneration.created_at) == now.day)
    )
    generations_this_month = await session.scalar(
        select(func.count(ContentGeneration.id))
        .where(extract("year", ContentGeneration.created_at) == now.year)
        .where(extract("month", ContentGeneration.created_at) == now.month)
    )
    return {
        "total_users": total_users or 0,
        "active_users": active_users or 0,
        "expired_users": expired_users or 0,
        "suspended_users": suspended_users or 0,
        "total_content_generations": total_generations or 0,
        "total_processed_images": total_images or 0,
        "generations_today": generations_today or 0,
        "generations_this_month": generations_this_month or 0,
    }
