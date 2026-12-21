# app/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=None)  # compose injects env
    database_url: str
    llm_base_url: str = "http://llama-swap:8080"
    rate_limit: str = "60/minute"


settings = Settings()
