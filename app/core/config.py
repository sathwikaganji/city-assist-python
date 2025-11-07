from pydantic import BaseModel
import os

class Settings(BaseModel):
    APP_NAME: str = "CityAssist ML API"
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://redis:6379/0")
    CACHE_TTL_SECONDS: int = 300

settings = Settings()
