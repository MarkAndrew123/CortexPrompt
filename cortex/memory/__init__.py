"""
Memory Subsystem - The Hippocampus of CortexPrompt

Three types of memory, inspired by how the human brain stores information:
- Semantic: Facts and rules ("what works")
- Procedural: Skills and templates ("how to do it")
- Episodic: Specific experiences ("what happened before")
"""

from .semantic import SemanticMemory
from .procedural import ProceduralMemory
from .episodic import EpisodicMemory

__all__ = ["SemanticMemory", "ProceduralMemory", "EpisodicMemory"]
