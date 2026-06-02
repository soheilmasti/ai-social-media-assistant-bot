from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject

from app.db.session import async_session_maker
from app.services.user_service import get_user_by_telegram_id
from app.utils.date_utils import is_expired


class DbUserMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        from_user = data.get("event_from_user")
        data["db_user"] = None
        if from_user:
            async with async_session_maker() as session:
                user = await get_user_by_telegram_id(session, from_user.id)
                if user and is_expired(user.expiration_date):
                    user.status = "expired"
                    await session.commit()
                data["db_user"] = user
        return await handler(event, data)
