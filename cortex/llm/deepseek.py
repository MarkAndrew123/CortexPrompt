"""
DeepSeek Provider - Official API

Uses DeepSeek's official API for analysis.
Very cost-effective and high performance.

Requires: pip install openai (DeepSeek is OpenAI-compatible)
"""

import re
import json
from typing import Dict, Any, Optional
from .base import BaseLLMProvider


class DeepSeekProvider(BaseLLMProvider):
    """
    Official DeepSeek API provider.
    
    Models:
    - deepseek-chat (V3)
    - deepseek-reasoner (R1)
    """
    
    def __init__(
        self, 
        api_key: str, 
        model: str = "deepseek-chat",
        **kwargs
    ):
        try:
            from openai import OpenAI
        except ImportError:
            raise ImportError(
                "openai package not installed. "
                "DeepSeek uses the openai client. Install with: pip install openai"
            )
        
        self._api_key = api_key
        self._model_name = model
        self._client = OpenAI(
            api_key=api_key, 
            base_url="https://api.deepseek.com"
        )
    
    @property
    def provider_name(self) -> str:
        return "deepseek"
    
    @property
    def model_name(self) -> str:
        return self._model_name
    
    def generate(self, prompt: str, system_prompt: str = None) -> str:
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        response = self._client.chat.completions.create(
            model=self._model_name,
            messages=messages,
            stream=False
        )
        return response.choices[0].message.content
    
    def analyze_prompt(self, prompt: str) -> Dict[str, Any]:
        """Deep analysis using DeepSeek."""
        # Similar implementation to standard providers
        system = "You are an expert prompt engineer. Analyze for clarity, structure, and risk. Return JSON."
        query = f'''Analyze this prompt:\n"""{prompt}"""\n\nReturn JSON with: clarity_score, structure_score, risk_score, overall_score, issues (list), suggestions (list), improved_version.'''
        
        try:
            res = self.generate(query, system)
            match = re.search(r'\{[\s\S]*\}', res)
            if match:
                result = json.loads(match.group())
                result["llm_powered"] = True
                result["provider"] = self.provider_name
                return result
            return {"error": "JSON parse failed", "raw": res}
        except Exception as e:
            return {"error": str(e), "provider": self.provider_name}

    def improve_prompt(self, prompt: str, context: str = None) -> str:
        sys = "Rewrite this prompt to be professional, clear, and structured. Return ONLY the improved prompt."
        return self.generate(f"Context: {context or ''}\nPrompt: {prompt}", sys)
    
    def detect_contradictions(self, prompt: str) -> Dict[str, Any]:
        return {"has_contradictions": False} # Placeholder implementation
