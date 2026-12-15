from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "AgriMarine Intel LK API"
    app_version: str = "0.1.0"

    postgres_host: str = "db"
    postgres_port: int = 5432
    postgres_db: str = "agrimarine_db"
    postgres_user: str = "agrimarine"
    postgres_password: str = ""

    redis_host: str = "redis"
    redis_port: int = 6379
    redis_password: str = ""


settings = Settings()