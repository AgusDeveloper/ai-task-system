from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "PMG Marketing AI Task System"
    app_env: str = "local"
    openai_api_key: str = ""
    openai_model: str = "gpt-4.1-mini"
    database_url: str = "postgresql+psycopg://pmg:pmg_password@localhost:5432/pmg_tasks"
    redis_url: str = "redis://localhost:6379/0"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()

