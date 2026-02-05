"""
CortexPrompt Configuration

Users must set their own API keys via environment variables:
- GROQ_API_KEY (recommended, free at console.groq.com)
- GEMINI_API_KEY 
- DEEPSEEK_API_KEY
"""

import os

# === DEFAULT LLM CONFIGURATION ===
DEFAULT_PROVIDER = "groq"
DEFAULT_MODEL = "llama-3.3-70b-versatile"

def get_api_key() -> str:
    """Get API key from environment variable."""
    provider = get_provider()
    if provider == "gemini":
        return os.environ.get("GEMINI_API_KEY", "")
    elif provider == "groq":
        return os.environ.get("GROQ_API_KEY", "")
    elif provider == "deepseek":
        return os.environ.get("DEEPSEEK_API_KEY", "")
    return ""


def get_provider() -> str:
    """Get the configured LLM provider."""
    return os.environ.get("CORTEX_LLM_PROVIDER", DEFAULT_PROVIDER)


def get_model() -> str:
    """Get the configured model name."""
    return os.environ.get("CORTEX_LLM_MODEL", DEFAULT_MODEL)

