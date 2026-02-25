from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # App
    APP_ENV: str = "development"
    SECRET_KEY: str = "change-this-to-a-long-random-secret-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://zomato:secret@localhost:5432/zomato"

    # Redis
    REDIS_URL: str = "redis://:secret@localhost:6379/0"

    # Elasticsearch
    ES_URL: str = "http://localhost:9200"

    # Razorpay
    RAZORPAY_KEY: str = ""
    RAZORPAY_SECRET: str = ""

    # Stripe (optional alternative)
    STRIPE_SECRET_KEY: str = ""

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
