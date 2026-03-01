from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    MASTODON_BASE_URL: str
    MASTODON_ACCESS_TOKEN: str
    DATABASE_URL: str = "sqlite:///./data/metrics.db"


settings = Settings()  # type: ignore
