# Shared LLM factory foundation
from frameworks.shared.settings import settings


class LLMFactory:
    """
    Shared LLM Factory.

    All frameworks (Google ADK, CrewAI, AutoGen, MCP)
    will use this class to obtain the configured model.
    """

    @staticmethod
    def provider() -> str:
        return settings.LLM_PROVIDER.lower()

    @staticmethod
    def model_name() -> str:
        return settings.MODEL_NAME

    @staticmethod
    def temperature() -> float:
        return settings.TEMPERATURE

    @staticmethod
    def max_tokens() -> int:
        return settings.MAX_TOKENS

    @staticmethod
    def configuration() -> dict:
        """
        Returns a provider-agnostic configuration.

        Framework-specific adapters will consume this.
        """

        return {
            "provider": settings.LLM_PROVIDER,
            "model": settings.MODEL_NAME,
            "temperature": settings.TEMPERATURE,
            "max_tokens": settings.MAX_TOKENS,
            "api_key": LLMFactory.api_key(),
        }

    @staticmethod
    def api_key():

        provider = settings.LLM_PROVIDER.lower()

        mapping = {
            "openrouter": settings.OPENROUTER_API_KEY,
            "gemini": settings.GEMINI_API_KEY,
            "openai": settings.OPENAI_API_KEY,
            "groq": settings.GROQ_API_KEY,
            "anthropic": settings.ANTHROPIC_API_KEY,
            "ollama": "",
        }

        return mapping.get(provider, "")
