from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.redis import RedisStorage
from redis.asyncio import Redis

from app.bot.handlers import admin, auth, image, start, user_flow, voice
from app.bot.middlewares.auth import DbUserMiddleware
from app.bot.middlewares.throttling import ThrottlingMiddleware
from app.core.config import get_settings


def create_dispatcher() -> Dispatcher:
    settings = get_settings()
    redis = Redis.from_url(settings.redis_url)
    dp = Dispatcher(storage=RedisStorage(redis))
    dp.update.middleware(DbUserMiddleware())
    dp.message.middleware(ThrottlingMiddleware())
    dp.include_router(start.router)
    dp.include_router(admin.router)
    dp.include_router(auth.router)
    dp.include_router(user_flow.router)
    dp.include_router(voice.router)
    dp.include_router(image.router)
    return dp


async def run_bot() -> None:
    settings = get_settings()
    bot = Bot(settings.telegram_bot_token)
    dp = create_dispatcher()
    await dp.start_polling(bot)
