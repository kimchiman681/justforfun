from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # App
    APP_NAME: str = "Korea Travel Curator"
    DEBUG: bool = False

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://user:password@localhost:5432/korea_travel"
    MONGODB_URL: str = "mongodb://localhost:27017/korea_travel"
    REDIS_URL: str = "redis://localhost:6379"

    # External APIs
    REDDIT_CLIENT_ID: str = ""
    REDDIT_CLIENT_SECRET: str = ""
    REDDIT_USER_AGENT: str = "KoreaTravelCurator/0.1"

    KAKAO_API_KEY: str = ""
    ODSAY_API_KEY: str = ""
    YOUTUBE_API_KEY: str = ""

    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
