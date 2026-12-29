"""App settings, loaded from .env and checked at startup."""

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    gemini_api_key: SecretStr
    groq_api_key: SecretStr
    timeout_seconds: int = 60


if __name__ == "__main__":
    print(Settings())
