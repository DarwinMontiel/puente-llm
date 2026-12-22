"""relevo-llm: una sola interfaz para modelos de lenguaje locales (Ollama) y en la nube (Groq)."""

from relevo_llm.errors import (
    AllProvidersFailedError,
    AuthenticationError,
    ProviderError,
    ProviderUnavailableError,
    RateLimitedError,
)
from relevo_llm.gateway import Gateway
from relevo_llm.types import Completion, Message

__version__ = "2.0.0"

__all__ = [
    "AllProvidersFailedError",
    "AuthenticationError",
    "Completion",
    "Gateway",
    "Message",
    "ProviderError",
    "ProviderUnavailableError",
    "RateLimitedError",
]
