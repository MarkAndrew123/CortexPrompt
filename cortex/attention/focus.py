"""
Focus Manager

Manages the brain's attention state and retrieves relevant context.
"""

from typing import Dict, Any, List, Optional
from dataclasses import asdict
from .filter import RelevanceFilter

class FocusManager:
    """
    Controls what the brain focuses on.
    Filters memory systems based on current task/context.
    """
    
    def __init__(self, memory_systems: Dict[str, Any]):
        """
        Initialize with references to memory systems.
        
        Args:
            memory_systems: Dict containing 'semantic', 'procedural', 'episodic'
        """
        self.memories = memory_systems
        self.current_context = None
        self.filter = RelevanceFilter()
        
    def set_context(self, context: str) -> None:
        """
        Explicitly set the current focus context.
        e.g. "writing python security code"
        """
        self.current_context = context
        print(f"🧠 Focus set to: '{context}'")
        
    def clear_context(self) -> None:
        """Clear specific focus."""
        self.current_context = None
        
    def get_relevant_memories(self, prompt: str) -> Dict[str, List[Dict[str, Any]]]:
        """
        Retrieve relevant memories for the given prompt + current context.
        
        Returns:
            Dict with 'procedural' (templates) and 'episodic' (past experiences)
        """
        # Combine prompt with set context for search
        query = f"{self.current_context} {prompt}" if self.current_context else prompt
        
        results = {
            "procedural": [],
            "episodic": []
        }
        
        # 1. Filter Procedural Memory (Templates)
        if "procedural" in self.memories:
            templates = self.memories["procedural"].get_all_templates()
            # Convert dataclass templates to dicts for filtering
            # templates is Dict[str, PromptTemplate]
            temp_list = []
            for name, tmpl in templates.items():
                if hasattr(tmpl, '__dict__'):
                    tmpl_dict = tmpl.__dict__.copy()
                else:
                    tmpl_dict = asdict(tmpl) # Fallback if dataclass
                tmpl_dict["id"] = name
                temp_list.append(tmpl_dict)
            
            results["procedural"] = self.filter.filter_memories(
                query,
                temp_list,
                threshold=0.1,
                get_text_fn=lambda x: f"{x.get('description', '')} {x.get('tags', [])}"
            )
            
        # 2. Filter Episodic Memory (Past Experiences)
        if "episodic" in self.memories:
            episodes = self.memories["episodic"].get_recent_episodes(limit=50)
            
            # Convert episode objects to dicts if needed, or handle in lambda
            processed_episodes = []
            for ep in episodes:
                if hasattr(ep, '__dict__'):
                    processed_episodes.append(ep.__dict__)
                else:
                    processed_episodes.append(ep)
            
            # We care about successful AND failed episodes that are similar
            results["episodic"] = self.filter.filter_memories(
                query,
                processed_episodes,
                threshold=0.15, 
                get_text_fn=lambda x: str(x.get("prompt", ""))
            )
            
        return results
