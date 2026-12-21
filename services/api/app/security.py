# app/security.py
import hashlib, secrets
from fastapi import Depends, HTTPException, Security
from fastapi.security import APIKeyHeader
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.db import get_db
from app.models import ApiKey

header = APIKeyHeader(name="X-API-Key", auto_error=False)


def hash_key(raw: str) -> str:
    return hashlib.sha256(raw.encode()).hexdigest()


def new_key() -> str:
    return secrets.token_urlsafe(64)  # how many bytes for 256 bits?


def require_api_key(raw: str | None = Security(header), db: Session = Depends(get_db)):
    if not raw:
        raise HTTPException(401)
    row = db.scalar(
        select(ApiKey).where(
            ApiKey.key_hash == hash_key(raw), ApiKey.revoked.is_(False)
        )
    )
    if row is None:
        raise HTTPException(401)
    return row
