from fastapi import Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.security import hash_key
from app.config import settings


def key_func(request: Request) -> str:
    raw = request.headers.get("X-API-Key")
    return f"key:{hash_key(raw)}" if raw else f"ip:{get_remote_address(request)}"


limiter = Limiter(
    key_func=key_func, default_limits=[settings.rate_limit], storage_uri="memory://"
)
