# app/main.py
from fastapi import FastAPI

app = FastAPI(title="aca-ai api")


@app.get("/ping")
def ping():
    return {"ok": "True"}
