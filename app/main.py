import asyncio

from app.bot.bot import run_bot
from app.core.logging import setup_logging


def main() -> None:
    setup_logging()
    asyncio.run(run_bot())


if __name__ == "__main__":
    main()
