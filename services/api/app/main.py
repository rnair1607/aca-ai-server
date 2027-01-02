# app/main.py
import httpx
from fastapi import FastAPI, Response, Depends
from sqlalchemy import text
from app.config import settings
from app.db import engine
from app.security import require_api_key
from app.limiter import limiter
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from app.log import log_requests
from prometheus_client import make_asgi_app

app = FastAPI(title="aca-ai api")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)
app.middleware("http")(log_requests)
app.mount("/metrics", make_asgi_app())


@app.get("/ping", dependencies=[Depends(require_api_key)])
def ping():
    return {"ok": "True"}


@app.get("/health")
@limiter.exempt
def health(response: Response):
    status = {"db": "error", "llm": "error"}
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        status["db"] = "ok"
    except Exception:
        pass
    try:
        r = httpx.get(
            f"{settings.llm_base_url.removesuffix(f"/v1")}/health/liveliness", timeout=2
        )
        if r.status_code == 200:
            status["llm"] = "ok"
    except httpx.HTTPError:
        pass
    if "error" in status.values():
        response.status_code = 503
    return status
