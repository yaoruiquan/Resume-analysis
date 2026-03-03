import redis
from app.core.config import settings
from typing import Optional, Dict, Any

_redis_client = None


def get_redis_client():
    global _redis_client
    if _redis_client is None:
        _redis_client = redis.Redis(
            host=settings.REDIS_HOST,
            port=settings.REDIS_PORT,
            password=settings.REDIS_PASSWORD,
            db=settings.REDIS_DB,
            decode_responses=True,
            socket_connect_timeout=5,
            socket_timeout=5,
        )
    return _redis_client


def get_cache(key: str) -> Optional[Dict[str, Any]]:
    try:
        client = get_redis_client()
        data = client.get(key)
        if data:
            import ast

            return ast.literal_eval(data)
        return None
    except Exception:
        return None


def set_cache(key: str, value: Dict[str, Any], ttl: Optional[int] = None):
    try:
        client = get_redis_client()
        ttl = ttl or settings.CACHE_TTL
        client.setex(key, ttl, str(value))
    except Exception:
        pass


def compute_md5(file_bytes: bytes) -> str:
    import hashlib

    return hashlib.md5(file_bytes).hexdigest()
