"""
LLM Integration - The External Brain Connection

Provides optional LLM-powered features for deeper analysis.
Users bring their own API keys - the package just provides integration.

Supported Providers:
- Gemini (Google AI)
- OpenAI
- Anthropic Claude
- Azure OpenAI
- Groq
- Ollama (local, free)
"""

from .base import BaseLLMProvider
from .gemini import GeminiProvider

__all__ = ["BaseLLMProvider", "GeminiProvider"]
