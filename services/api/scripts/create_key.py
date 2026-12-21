import sys
from sqlalchemy import select
from app.db import SessionLocal
from app.models import User, ApiKey
from app.security import new_key, hash_key

email = sys.argv[1]
with SessionLocal() as db:
    user = db.scalar(select(User).where(User.email == email))
    if user is None:
        user = User(email=email)
        db.add(user)
        db.flush()
    raw = new_key()
    db.add(ApiKey(user_id=user.id, key_hash=hash_key(raw)))
    db.commit()
print(raw)
