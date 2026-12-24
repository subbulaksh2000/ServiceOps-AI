
from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Application
    app_name: str = "ServiceOps AI"
    app_version: str = "0.1.0"
    app_env: str = "development"
    debug: bool = False
    api_host: str = "127.0.0.1"
    api_port: int = 8000

    # Database
    database_url: SecretStr = SecretStr("")

    # OpenAI
    openai_api_key: SecretStr = SecretStr("")
    openai_model: str = ""

    # Security
    secret_key: SecretStr = SecretStr("")

    # Logging
    log_level: str = "INFO"

    # Feature flags
    enable_ai_agents: bool = False
    enable_email_integration: bool = False
    enable_ado_integration: bool = False
    enable_jira_integration: bool = False
    enable_human_approval: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
