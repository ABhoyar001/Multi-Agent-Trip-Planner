from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "AI Travel Planner API"

    VERSION: str = "1.0.0"

    DESCRIPTION: str = "Production Ready AI Travel Planner"

    DEBUG: bool = True

    HOST: str = "127.0.0.1"

    PORT: int = 8000

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()
