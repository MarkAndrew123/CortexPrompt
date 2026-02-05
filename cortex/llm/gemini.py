"""
Gemini Provider - Google AI Integration

Uses Google's Gemini models for LLM-powered prompt analysis.
Requires: pip install google-genai

Usage:
    provider = GeminiProvider(api_key="your-key", model="gemini-2.0-flash")
    analysis = provider.analyze_prompt("Your prompt here")
"""

import json
import re
from typing import Dict, Any, Optional
from .base import BaseLLMProvider


class GeminiProvider(BaseLLMProvider):
    """
    Google Gemini LLM provider.
    
    Recommended models:
    - gemini-2.0-flash: Fast, latest (recommended)
    - gemini-2.0-flash-lite: Even faster, lighter
    - gemini-1.5-pro: More capable, slower
    """
    
    def __init__(
        self, 
        api_key: str, 
        model: str = "gemini-2.0-flash",
        **kwargs
    ):
        """
        Initialize Gemini provider.
        
        Args:
            api_key: Your Google AI API key
            model: Model to use (default: gemini-2.0-flash)
        """
        try:
            from google import genai
        except ImportError:
            raise ImportError(
                "google-genai package not installed. "
                "Install with: pip install google-genai"
            )
        
        self._api_key = api_key
        self._model_name = model
        
        # Create client
        self._client = genai.Client(api_key=api_key)
    
    @property
    def provider_name(self) -> str:
        return "gemini"
    
    @property
    def model_name(self) -> str:
        return self._model_name
    
    def generate(self, prompt: str, system_prompt: str = None) -> str:
        """Generate a response from Gemini."""
        full_prompt = prompt
        if system_prompt:
            full_prompt = f"{system_prompt}\n\n{prompt}"
        
        response = self._client.models.generate_content(
            model=self._model_name,
            contents=full_prompt
        )
        return response.text
    
    def analyze_prompt(self, prompt: str) -> Dict[str, Any]:
        """
        Use Gemini to deeply analyze a prompt.
        
        This is the LLM-powered version of evaluation - it can catch
        semantic issues that rule-based analysis misses.
        """
        analysis_prompt = f'''You are an expert prompt engineer analyzing a prompt for quality.

Analyze this prompt and provide a structured assessment:

"""
{prompt}
"""

Provide your analysis in this exact JSON format:
{{
    "clarity_score": 0.0-1.0,
    "specificity_score": 0.0-1.0,
    "structure_score": 0.0-1.0,
    "risk_score": 0.0-1.0,
    "overall_score": 0.0-1.0,
    "intent": "What the user is trying to achieve",
    "issues": ["List of problems with this prompt"],
    "contradictions": ["Any contradictory instructions"],
    "ambiguities": ["Unclear or ambiguous elements"],
    "suggestions": ["Specific improvement suggestions"],
    "improved_version": "A better version of this prompt"
}}

Be critical but constructive. Focus on actionable improvements.
Return ONLY valid JSON, no other text.'''
        
        try:
            response = self.generate(analysis_prompt)
            
            # Extract JSON from response (handle markdown code blocks)
            json_match = re.search(r'\{[\s\S]*\}', response)
            if json_match:
                result = json.loads(json_match.group())
                result["llm_powered"] = True
                result["provider"] = self.provider_name
                result["model"] = self.model_name
                return result
            else:
                return {
                    "error": "Could not parse LLM response",
                    "raw_response": response[:500]
                }
        except json.JSONDecodeError as e:
            return {
                "error": f"JSON parsing error: {str(e)}",
                "raw_response": response[:500] if 'response' in dir() else None
            }
        except Exception as e:
            return {
                "error": str(e),
                "llm_powered": True,
                "provider": self.provider_name
            }
    
    def improve_prompt(self, prompt: str, context: str = None) -> str:
        """
        Use Gemini to improve/rewrite a prompt.
        
        Returns an optimized version that should perform better.
        """
        context_section = ""
        if context:
            context_section = f"\nContext about intended use: {context}\n"
        
        improve_prompt = f'''You are an expert prompt engineer. Rewrite this prompt to be more effective.
{context_section}
Original prompt:
"""
{prompt}
"""

Create an improved version that:
1. Has a clear role/persona if appropriate
2. Specifies the exact task clearly
3. Includes output format requirements
4. Has appropriate constraints
5. Removes ambiguity
6. Maintains the original intent

Return ONLY the improved prompt, no explanations.'''
        
        return self.generate(improve_prompt)
    
    def detect_contradictions(self, prompt: str) -> Dict[str, Any]:
        """
        Use Gemini to detect contradictions in a prompt.
        
        This catches semantic contradictions that rules can't detect.
        """
        detect_prompt = f'''Analyze this prompt for contradictions or conflicting instructions:

"""
{prompt}
"""

List any contradictions found. Consider:
- Conflicting requirements (e.g., "brief but comprehensive")
- Incompatible audiences (e.g., "for experts but explain basics")
- Contradictory constraints
- Logical impossibilities

Return JSON:
{{
    "has_contradictions": true/false,
    "contradictions": ["list of contradictions found"],
    "severity": "none/low/medium/high"
}}

Return ONLY valid JSON.'''
        
        try:
            response = self.generate(detect_prompt)
            json_match = re.search(r'\{[\s\S]*\}', response)
            if json_match:
                return json.loads(json_match.group())
        except:
            pass
        
        return {"has_contradictions": False, "contradictions": [], "severity": "none"}
    
    def suggest_template(self, task_description: str) -> str:
        """
        Use Gemini to generate a custom template for a task.
        """
        template_prompt = f'''Create a prompt template for this task:

Task: {task_description}

Create a reusable template with:
1. A clear role/persona
2. Specific instructions
3. Placeholders in {{BRACKETS}} for variable content
4. Output format specification
5. Relevant constraints

Return ONLY the template, no explanations.'''
        
        return self.generate(template_prompt)
