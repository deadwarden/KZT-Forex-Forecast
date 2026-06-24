"""In-memory TTL cache with optional Redis backend."""

import json
import time
from typing import Any

_store: dict[str, tuple[Any, float]] = {}

try:
    import redis.asyncio as aioredis
    _redis: aioredis.Redis | None = None
except ImportError:
    _redis = None


async def init_redis(url: str) -> None:
    global _redis
    try:
        import redis.asyncio as aioredis
        _redis = aioredis.from_url(url, decode_responses=True)
        await _redis.ping()
    except Exception:
        _redis = None


async def cache_get(key: str) -> Any | None:
    if _redis:
        try:
            val = await _redis.get(key)
            if val is not None:
                return json.loads(val)
        except Exception:
            pass
    entry = _store.get(key)
    if entry and time.time() < entry[1]:
        return entry[0]
    return None


async def cache_set(key: str, value: Any, ttl: int = 3600) -> None:
    if _redis:
        try:
            await _redis.setex(key, ttl, json.dumps(value, default=str))
            return
        except Exception:
            pass
    _store[key] = (value, time.time() + ttl)


async def cache_delete(key: str) -> None:
    _store.pop(key, None)
    if _redis:
        try:
            await _redis.delete(key)
        except Exception:
            pass


def make_forecast_key(currency: str, horizon: str) -> str:
    return f"forecast:{currency.upper()}:{horizon}"


def make_macro_key(currency: str) -> str:
    return f"macro:{currency.upper()}"
