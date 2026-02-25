from fastapi import Request, HTTPException
from app.core.cache import redis_client


async def rate_limit(request: Request, limit: int = 60, window: int = 60):
    """
    Dependency — allows `limit` requests per `window` seconds per IP.
    Usage: add  dependencies=[Depends(rate_limit)]  to any router.
    """
    ip = request.client.host
    key = f"rate:{ip}"

    count = await redis_client.incr(key)
    if count == 1:
        # First request — set expiry
        await redis_client.expire(key, window)

    if count > limit:
        raise HTTPException(
            status_code=429,
            detail=f"Too many requests. Limit: {limit} per {window}s.",
        )
