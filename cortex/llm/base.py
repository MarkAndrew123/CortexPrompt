"""
Base LLM Provider - Abstract Interface

All LLM providers implement this interface, allowing the brain
to work with any LLM backend.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional


class BaseLLMProvider(ABC):
    """
    Abstract base class for LLM providers.
    
    All providers (Gemini, OpenAI, Claude, etc.) implement this interface.
    This allows the PromptBrain to work with any LLM backend.
    """
    
    @abstractmethod
    def __init__(self, api_key: str, model: str = None, **kwargs):
        """
        Initialize the provider.
        
        Args:
            api_key: API key for the provider (user-provided)
            model: Model name to use
            **kwargs: Provider-specific options
        """
        pass
    
    @abstractmethod
    def generate(self, prompt: str, system_prompt: str = None) -> str:
        """
        Generate a response from the LLM.
        
        Args:
            prompt: The user prompt
            system_prompt: Optional system/context prompt
            
        Returns:
            The LLM's response text
        """
        pass
    
    @abstractmethod
    def analyze_prompt(self, prompt: str) -> Dict[str, Any]:
        """
        Use the LLM to analyze a prompt for quality.
        
        Args:
            prompt: The prompt to analyze
            
        Returns:
            Analysis dict with scores, issues, suggestions
        """
        pass
    
    @abstractmethod
    def improve_prompt(self, prompt: str, context: str = None) -> str:
        """
        Use the LLM to improve/rewrite a prompt.
        
        Args:
            prompt: The prompt to improve
            context: Optional context about what the prompt should do
            
        Returns:
            Improved version of the prompt
        """
        pass
    
    @property
    @abstractmethod
    def provider_name(self) -> str:
        """Return the name of this provider."""
        pass
    
    @property
    @abstractmethod
    def model_name(self) -> str:
        """Return the model being used."""
        pass
