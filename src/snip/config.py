from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str
    redis_url: str
    base_url: str = "http://localhost:8000"
    cache_ttl_seconds: int = 3600

    model_config = {"env_file": ".env"}


settings = Settings()
