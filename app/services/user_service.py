from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.constants import UserStatus
from app.core.security import hash_password, verify_password
from app.db.models import AuditLog, User
from app.utils.date_utils import days_from_now, is_expired, utcnow


async def get_user_by_telegram_id(session: AsyncSession, telegram_id: int) -> User | None:
    result = await session.execute(select(User).where(User.telegram_id == telegram_id))
    return result.scalar_one_or_none()


async def get_user_by_username(session: AsyncSession, username: str) -> User | None:
    result = await session.execute(select(User).where(User.username == username.strip()))
    return result.scalar_one_or_none()


async def authenticate_user(session: AsyncSession, username: str, password: str, telegram_id: int) -> User | None:
    user = await get_user_by_username(session, username)
    if not user or not verify_password(password, user.password_hash):
        return None
    if is_expired(user.expiration_date):
        user.status = UserStatus.EXPIRED.value
        await session.commit()
        return user
    user.telegram_id = telegram_id
    user.last_login_at = utcnow()
    await session.commit()
    await session.refresh(user)
    return user


async def create_user(
    session: AsyncSession,
    username: str,
    password: str,
    full_name: str,
    access_days: int,
    actor_user_id: int | None = None,
) -> User:
    user = User(
        username=username.strip(),
        password_hash=hash_password(password),
        full_name=full_name.strip(),
        status=UserStatus.ACTIVE.value,
        activation_date=utcnow(),
        expiration_date=days_from_now(access_days),
    )
    session.add(user)
    await session.flush()
    session.add(AuditLog(actor_user_id=actor_user_id, action="create_user", target_user_id=user.id))
    await session.commit()
    await session.refresh(user)
    return user


async def list_users(session: AsyncSession) -> list[User]:
    result = await session.execute(select(User).order_by(User.created_at.desc()))
    return list(result.scalars().all())


async def update_user_status(session: AsyncSession, user_id: int, status: str, actor_user_id: int | None = None) -> bool:
    user = await session.get(User, user_id)
    if not user:
        return False
    user.status = status
    session.add(AuditLog(actor_user_id=actor_user_id, action=f"set_status:{status}", target_user_id=user.id))
    await session.commit()
    return True


async def extend_access(session: AsyncSession, user_id: int, days: int, actor_user_id: int | None = None) -> bool:
    user = await session.get(User, user_id)
    if not user:
        return False
    base: datetime = user.expiration_date if user.expiration_date and user.expiration_date > utcnow() else utcnow()
    user.expiration_date = base + (days_from_now(days) - utcnow())
    user.status = UserStatus.ACTIVE.value
    session.add(AuditLog(actor_user_id=actor_user_id, action="extend_access", target_user_id=user.id, metadata_json={"days": days}))
    await session.commit()
    return True


async def delete_user(session: AsyncSession, user_id: int, actor_user_id: int | None = None) -> bool:
    user = await session.get(User, user_id)
    if not user:
        return False
    session.add(AuditLog(actor_user_id=actor_user_id, action="delete_user", target_user_id=user.id))
    await session.delete(user)
    await session.commit()
    return True


async def profile_is_complete(user: User) -> bool:
    return all(
        [
            user.full_name,
            user.brand_name,
            user.industry,
            user.target_audience,
            user.default_language,
            user.default_platform,
            user.preferred_persona,
            user.default_goal,
        ]
    )
