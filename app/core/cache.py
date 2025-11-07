from redis import Redis
from .config import settings

redis = Redis.from_url(settings.REDIS_URL, decode_responses=True)

def cache_get(key: str):
    try:
        return redis.get(key)
    except Exception:
        return None

def cache_set(key: str, value: str, ttl: int | None = None):
    try:
        redis.set(key, value, ex=ttl or settings.CACHE_TTL_SECONDS)
    except Exception:
        pass
