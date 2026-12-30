import os

from pydantic_settings import BaseSettings

# Vercel only allows writing under /tmp, and that space is cleared between instances.
_ON_VERCEL = bool(os.getenv("VERCEL"))
_HOST = os.getenv("VERCEL_PROJECT_PRODUCTION_URL")


class Settings(BaseSettings):
    APP_NAME: str = "LeadAggregator"
    APP_ENV: str = "development"
    SECRET_TOKEN: str = ""  # required by the webhook
    PUBLIC_BASE_URL: str = f"https://{_HOST}" if _HOST else "http://127.0.0.1:8000"
    SAMPLE_LEADS_ENABLED: bool = False
    DATABASE_URL: str = "sqlite:////tmp/leads.db" if _ON_VERCEL else "sqlite:///./leads.db"
    LEAD_EXPIRY_DAYS: int = 30
    SCHEDULER_INTERVAL_MINUTES: int = 60
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    NOTIFICATION_EMAIL: str = ""

    class Config:
        env_file = ".env"


settings = Settings()