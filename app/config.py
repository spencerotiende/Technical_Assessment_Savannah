from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # No default on purpose: the app refuses to start without a database URL
    # instead of silently falling back to something insecure.
    database_url: str

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
