from pydantic_settings import BaseSettings, SettingsConfigDict


class AISettings(BaseSettings):
    """
    Shared AI settings for all agentic frameworks.
    """

    # Provider
    LLM_PROVIDER: str = "openrouter"

    # Model
    MODEL_NAME: str = "meta-llama/llama-3.3-70b-instruct"

    # Keys
    OPENROUTER_API_KEY: str = ""

    GEMINI_API_KEY: str = ""

    OPENAI_API_KEY: str = ""

    GROQ_API_KEY: str = ""

    ANTHROPIC_API_KEY: str = ""

    OLLAMA_BASE_URL: str = "http://localhost:11434"

    # General
    TEMPERATURE: float = 0.2

    MAX_TOKENS: int = 4096

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = AISettings()
