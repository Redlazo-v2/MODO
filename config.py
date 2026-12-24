from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    openrouter_api_key: str
    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    openrouter_default_model: str = "openai/gpt-6-luna"

    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/modo_bot"

    redis_url: str = "redis://localhost:6379/0"
    redis_conversation_ttl: int = 86400
    redis_config_ttl: int = 3600

    app_host: str = "0.0.0.0"
    app_port: int = 8002
    log_level: str = "info"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


@lru_cache
def get_settings() -> Settings:
    return Settings()
