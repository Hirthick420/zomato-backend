import json
from typing import Optional, Any

import redis.asyncio as redis

from app.core.config import settings

# Single shared Redis client
redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)


async def get_cache(key: str) -> Optional[Any]:
    """Return parsed JSON from Redis, or None on miss."""
    data = await redis_client.get(key)
    return json.loads(data) if data else None


async def set_cache(key: str, value: Any, ttl: int = 300) -> None:
    """Store value as JSON with TTL (seconds). Default: 5 minutes."""
    await redis_client.setex(key, ttl, json.dumps(value))


async def invalidate_cache(key: str) -> None:
    """Delete a single cache key (call this when data changes)."""
    await redis_client.delete(key)


async def invalidate_pattern(pattern: str) -> None:
    """Delete all keys matching a pattern e.g. 'restaurant:*'"""
    keys = await redis_client.keys(pattern)
    if keys:
        await redis_client.delete(*keys)
