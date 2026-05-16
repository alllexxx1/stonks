from decimal import Decimal
from functools import lru_cache
from typing import Literal

from pydantic import Field, PostgresDsn, RedisDsn, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

Environment = Literal["local", "test", "staging", "production"]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="STONKS_", env_file=".env", extra="ignore")

    environment: Environment = Field(default="local", alias="STONKS_ENV")
    api_name: str = "Stonks API"
    database_url: PostgresDsn = "postgresql+asyncpg://stonks:stonks@localhost:5432/stonks"  # type: ignore[assignment]
    redis_url: RedisDsn = "redis://localhost:6379/0"  # type: ignore[assignment]
    jwt_secret: str = "change-me-only-for-local-development"
    jwt_algorithm: str = "HS256"
    access_token_ttl_seconds: int = 900
    refresh_token_ttl_days: int = 30
    starting_cash_rub: Decimal = Decimal("1000000.00")
    starting_cash_usd: Decimal = Decimal("10000.00")
    quote_staleness_seconds: int = 900
    log_level: str = "INFO"
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"

    @property
    def is_local(self) -> bool:
        return self.environment in {"local", "test"}

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

    @field_validator("jwt_secret")
    @classmethod
    def validate_jwt_secret(cls, value: str) -> str:
        if len(value) < 32 and value != "change-me-only-for-local-development":
            msg = "STONKS_JWT_SECRET must be at least 32 characters"
            raise ValueError(msg)
        return value



@lru_cache
def get_settings() -> Settings:
    return Settings()
