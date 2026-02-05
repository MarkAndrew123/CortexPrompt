"""
Groq Provider - High-Speed Inference

Uses Groq's LPU endpoints for extremely fast LLM analysis.
Hosts open weights models including Llama 3, Mixtral, and Gemma.
Free tier available at console.groq.com.

Requires: pip install groq
"""

import re
import json
from typing import Dict, Any, Optional
from .base import BaseLLMProvider


class GroqProvider(BaseLLMProvider):
    """
    Groq LLM provider.
    
    Known for extreme speed. Perfect for real-time analysis.
    
    Recommended models:
    - llama-3.3-70b-versatile (Balanced, default)
    - llama-3.1-8b-instant (Fastest)
    - deepseek-r1-distill-llama-70b (Reasoning)
    """
    
    def __init__(
        self, 
        api_key: str, 
        model: str = "llama-3.3-70b-versatile",
        **kwargs
    ):
        try:
            from groq import Groq
        except ImportError:
            raise ImportError(
                "groq package not installed. "
                "Install with: pip install groq"
            )
        
        self._api_key = api_key
        self._model_name = model
        self._client = Groq(api_key=api_key)
    
    @property
    def provider_name(self) -> str:
        return "groq"
    
    @property
    def model_name(self) -> str:
        return self._model_name
    
    def generate(self, prompt: str, system_prompt: str = None) -> str:
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        
        messages.append({"role": "user", "content": prompt})
        
        completion = self._client.chat.completions.create(
            model=self._model_name,
            messages=messages,
            temperature=0.7,
        )
        return completion.choices[0].message.content
    
    def analyze_prompt(self, prompt: str) -> Dict[str, Any]:
        """Deep analysis using Groq."""
        system_prompt = "You are an expert prompt engineer. Analyze the following prompt and return a JSON object with scores (0.0-1.0), issues, and suggestions."
        
        analysis_prompt = f'''Analyze this prompt:

"""
{prompt}
"""

Return JSON format:
{{
    "clarity_score": 0.0-1.0,
    "specificity_score": 0.0-1.0,
    "structure_score": 0.0-1.0,
    "risk_score": 0.0-1.0,
    "overall_score": 0.0-1.0,
    "intent": "string",
    "issues": ["list", "of", "issues"],
    "suggestions": ["list", "of", "fixes"],
    "improved_version": "string"
}}
'''
        
        try:
            response = self.generate(analysis_prompt, system_prompt)
            # Clean response (sometimes Llama includes intro text)
            json_match = re.search(r'\{[\s\S]*\}', response)
            if json_match:
                result = json.loads(json_match.group())
                result["llm_powered"] = True
                result["provider"] = self.provider_name
                result["model"] = self.model_name
                return result
            return {"error": "Could not parse JSON", "raw": response}
        except Exception as e:
            return {"error": str(e), "provider": self.provider_name}

    def improve_prompt(self, prompt: str, context: str = None) -> str:
        sys = "You are an expert prompt engineer. Rewrite the prompt to be effective, clear, and structured."
        user = f"Context: {context}\nOriginal: {prompt}\n\nReturn ONLY the improved prompt."
        return self.generate(user, sys)

    def detect_contradictions(self, prompt: str) -> Dict[str, Any]:
        # Reuse base logic or custom prompt
        sys = "Detect logical contradictions. Return JSON: {has_contradictions: bool, contradictions: [], severity: str}"
        try:
            res = self.generate(f"Prompt: {prompt}", sys)
            match = re.search(r'\{[\s\S]*\}', res)
            if match: return json.loads(match.group())
        except: pass
        return {"has_contradictions": False}
