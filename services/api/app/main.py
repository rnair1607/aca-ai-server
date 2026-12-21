# app/main.py
from fastapi import FastAPI

import httpx
from fastapi import FastAPI, Response
from sqlalchemy import text
from app.config import settings
from app.db import engine

app = FastAPI(title="aca-ai api")


@app.get("/ping")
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
        r = httpx.get(f"{settings.llm_base_url}/health", timeout=5000)
        if r.status_code == 200:
            status["llm"] = "ok"
    except httpx.HTTPError:
        pass
    if "error" in status.values():
        response.status_code = 503
    return status
