"""
CortexPrompt - Brain-Inspired Prompt Engineering Toolkit

A package that applies neuroscience principles to help craft,
evaluate, and optimize prompts for LLMs.
"""

from .brain import PromptBrain
from .memory import SemanticMemory, ProceduralMemory, EpisodicMemory

__version__ = "0.1.0"
__all__ = [
    "PromptBrain",
    "SemanticMemory",
    "ProceduralMemory",
    "EpisodicMemory",
]
