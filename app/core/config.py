from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    telegram_bot_token: str = Field(..., alias="TELEGRAM_BOT_TOKEN")
    gemini_api_key: str = Field(..., alias="GEMINI_API_KEY")
    admin_ids: str = Field("", alias="ADMIN_IDS")
    database_url: str = Field(..., alias="DATABASE_URL")
    redis_url: str = Field(..., alias="REDIS_URL")
    log_channel_id: str | None = Field(default=None, alias="LOG_CHANNEL_ID")
    backup_channel_id: str | None = Field(default=None, alias="BACKUP_CHANNEL_ID")
    app_env: str = Field("local", alias="APP_ENV")
    default_timezone: str = Field("Europe/Madrid", alias="DEFAULT_TIMEZONE")
    media_root: str = Field("storage", alias="MEDIA_ROOT")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @property
    def admin_id_set(self) -> set[int]:
        ids: set[int] = set()
        for raw in self.admin_ids.split(","):
            raw = raw.strip()
            if raw:
                ids.add(int(raw))
        return ids


@lru_cache
def get_settings() -> Settings:
    return Settings()
