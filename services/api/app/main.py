# app/main.py
import httpx
from fastapi import FastAPI, Response, Depends
from sqlalchemy import text
from app.config import settings
from app.db import engine
from app.security import require_api_key

app = FastAPI(title="aca-ai api")


@app.get("/ping", dependencies=[Depends(require_api_key)])
def ping():
    return {"ok": "True"}


@app.get("/health")
def health(response: Response):
    status = {"db": "error", "llm": "error"}
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        status["db"] = "ok"
    except Exception:
        pass
    try:
        r = httpx.get(f"{settings.llm_base_url}/health", timeout=2)
        if r.status_code == 200:
            status["llm"] = "ok"
    except httpx.HTTPError:
        pass
    if "error" in status.values():
        response.status_code = 503
    return status
