from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg://tracker:tracker@db:5432/tracker"
    secret_key: str = "dev-only-insecure-secret-key-change-me-please"
    access_token_expire_minutes: int = 60 * 24  # 1 day
    cors_origins: list[str] = ["http://localhost:3000"]

    # Auth cookie. Set COOKIE_SECURE=true behind HTTPS in production.
    cookie_name: str = "access_token"
    cookie_secure: bool = False


settings = Settings()
