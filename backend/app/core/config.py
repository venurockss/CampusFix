from functools import lru_cache
from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List


class Settings(BaseSettings):
    app_name: str = "CampusFix API"
    environment: str = Field(default="development")
    secret_key: str = Field(default="CHANGE_ME_SUPER_SECRET")
    access_token_expire_minutes: int = 60 * 24
    algorithm: str = "HS256"

    database_url: str

    # SQLite by default; override with env var for Postgres
    sql_alchemy_database_uri: str = Field(default="postgresql://neondb_owner:npg_T3DWFJaMpUX7@ep-lingering-hat-adqtoi8q-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require")

    cors_allow_origins: List[str] = [
        "http://localhost",
        "http://localhost:19006",
        "http://localhost:8081",
        "http://127.0.0.1",
        "http://127.0.0.1:19006",
        "exp://127.0.0.1:19000",
        "http://192.168.0.0/16",
        "*",
    ]

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()



