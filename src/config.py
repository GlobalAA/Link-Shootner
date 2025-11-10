from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    sup_postgresql_url: SecretStr = Field(..., alias="SUPABASE_POSTGRESQL_URL")

    model_config = SettingsConfigDict(
        env_file=Path(__file__).parent.parent / ".env",
        env_file_encoding="utf-8",
    )


config = Config()  # pyright: ignore[reportCallIssue]
