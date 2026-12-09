from functools import lru_cache

from pydantic import Field, PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    pg_dsn: PostgresDsn = Field(validation_alias="DATABASE_URL")


@lru_cache
def get_settings() -> Settings:
    print("Creating settings")
    return Settings()
