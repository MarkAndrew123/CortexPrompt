"""
Episodic Memory - "What Happened Before"

Inspired by the brain's episodic memory system in the hippocampus.
Stores specific experiences - particular prompts and their outcomes.

Like remembering a specific birthday party vs. knowing what birthdays are,
this module remembers specific prompt attempts and what happened.
"""

from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from datetime import datetime
import json
import os
from collections import defaultdict


@dataclass
class PromptEpisode:
    """A single prompt experience with its outcome."""
    prompt: str
    task_type: str
    outcome: str  # "success", "failure", "partial"
    notes: str = ""
    score: Optional[float] = None  # 0-1 quality score if available
    context: Dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    
    # Extracted features for pattern matching
    features: Dict[str, Any] = field(default_factory=dict)


class EpisodicMemory:
    """
    The brain's experience database for prompt engineering.
    
    Like episodic memory in humans, this stores specific events
    with their context, allowing learning from past experiences.
    
    Brain Analogy:
    - Hippocampus binds together elements of an experience
    - Emotional significance strengthens memory traces
    - Similar cues trigger recall of related episodes
    """
    
    def __init__(self, storage_path: Optional[str] = None, max_episodes: int = 1000):
        self._episodes: Dict[str, List[PromptEpisode]] = defaultdict(list)
        self._storage_path = storage_path
        self._max_episodes = max_episodes
        
        if storage_path and os.path.exists(storage_path):
            self._load_from_storage()
    
    def record(
        self,
        prompt: str,
        task_type: str,
        outcome: str,
        notes: str = "",
        score: Optional[float] = None,
        context: Optional[Dict[str, Any]] = None
    ) -> PromptEpisode:
        """
        Record a prompt experience.
        Like forming an episodic memory after an event.
        """
        # Extract features for future pattern matching
        features = self._extract_features(prompt)
        
        episode = PromptEpisode(
            prompt=prompt,
            task_type=task_type.lower(),
            outcome=outcome.lower(),
            notes=notes,
            score=score,
            context=context or {},
            features=features
        )
        
        self._episodes[task_type.lower()].append(episode)
        
        # Memory consolidation - keep only most relevant episodes
        self._consolidate_memory(task_type.lower())
        
        # Auto-save if storage path is set
        if self._storage_path:
            self.save_to_storage()
        
        return episode
    
    def _extract_features(self, prompt: str) -> Dict[str, Any]:
        """
        Extract features from a prompt for pattern matching.
        Like the hippocampus encoding salient features of an experience.
        """
        words = prompt.lower().split()
        
        return {
            "length": len(prompt),
            "word_count": len(words),
            "has_role": any(phrase in prompt.lower() for phrase in ["you are", "act as", "as a"]),
            "has_format": any(word in prompt.lower() for word in ["format", "json", "markdown", "list", "bullet"]),
            "has_examples": any(word in prompt.lower() for word in ["example", "for instance", "such as", "e.g."]),
            "has_constraints": any(word in prompt.lower() for word in ["must", "should", "don't", "avoid", "never"]),
            "has_steps": any(word in prompt.lower() for word in ["step", "first", "then", "finally", "1.", "2."]),
            "question_count": prompt.count("?"),
            "imperative_start": words[0] in ["write", "create", "generate", "analyze", "explain", "summarize", "list"] if words else False,
        }
    
    def _consolidate_memory(self, task_type: str) -> None:
        """
        Memory consolidation - like sleeping brain processing memories.
        Keeps the most informative episodes, discards redundant ones.
        """
        episodes = self._episodes[task_type]
        
        if len(episodes) <= self._max_episodes:
            return
        
        # Prioritize: recent + successful + unique
        scored_episodes = []
        for i, ep in enumerate(episodes):
            recency_score = i / len(episodes)  # More recent = higher
            success_score = 1.0 if ep.outcome == "success" else 0.5 if ep.outcome == "partial" else 0.0
            # Uniqueness based on length diversity
            length_bucket = ep.features.get("length", 0) // 100
            
            total_score = recency_score * 0.4 + success_score * 0.4 + (length_bucket % 10) * 0.02
            scored_episodes.append((total_score, ep))
        
        # Keep top episodes
        scored_episodes.sort(key=lambda x: x[0], reverse=True)
        self._episodes[task_type] = [ep for _, ep in scored_episodes[:self._max_episodes]]
    
    def recall(
        self,
        task_type: str,
        outcome_filter: Optional[str] = None,
        limit: int = 10
    ) -> List[PromptEpisode]:
        """
        Recall past episodes, optionally filtered by outcome.
        Like cued recall in memory - the task type triggers related memories.
        """
        episodes = self._episodes.get(task_type.lower(), [])
        
        if outcome_filter:
            episodes = [ep for ep in episodes if ep.outcome == outcome_filter.lower()]
        
        # Return most recent first
        # Return most recent first
        return sorted(episodes, key=lambda x: x.timestamp, reverse=True)[:limit]
    
    def get_recent_episodes(self, limit: int = 50) -> List[PromptEpisode]:
        """
        Get recently added episodes across all task types.
        Used for context-aware filtering.
        """
        all_episodes = []
        for episodes in self._episodes.values():
            all_episodes.extend(episodes)
        
        # Sort by timestamp descending
        return sorted(all_episodes, key=lambda x: x.timestamp, reverse=True)[:limit]
    
    def recall_similar(self, prompt: str, task_type: str, limit: int = 5) -> List[PromptEpisode]:
        """
        Recall episodes similar to a given prompt.
        Like associative memory - similar cues trigger similar memories.
        """
        target_features = self._extract_features(prompt)
        episodes = self._episodes.get(task_type.lower(), [])
        
        # Score episodes by feature similarity
        scored = []
        for ep in episodes:
            similarity = self._compute_similarity(target_features, ep.features)
            scored.append((similarity, ep))
        
        scored.sort(key=lambda x: x[0], reverse=True)
        return [ep for _, ep in scored[:limit]]
    
    def _compute_similarity(self, features1: Dict, features2: Dict) -> float:
        """Compute feature similarity between two prompts."""
        if not features1 or not features2:
            return 0.0
        
        matches = 0
        total = 0
        
        # Boolean feature matching
        bool_features = ["has_role", "has_format", "has_examples", "has_constraints", "has_steps", "imperative_start"]
        for feat in bool_features:
            if feat in features1 and feat in features2:
                if features1[feat] == features2[feat]:
                    matches += 1
                total += 1
        
        # Numeric feature similarity (length, word count)
        if "length" in features1 and "length" in features2:
            len_diff = abs(features1["length"] - features2["length"])
            max_len = max(features1["length"], features2["length"], 1)
            matches += 1 - (len_diff / max_len)
            total += 1
        
        return matches / total if total > 0 else 0.0
    
    def get_success_patterns(self, task_type: str) -> Dict[str, float]:
        """
        Analyze what features correlate with success.
        Like the brain learning from rewards - what led to good outcomes?
        """
        successful = self.recall(task_type, outcome_filter="success", limit=100)
        failed = self.recall(task_type, outcome_filter="failure", limit=100)
        
        if not successful:
            return {}
        
        # Calculate feature prevalence in successful vs failed prompts
        patterns = {}
        bool_features = ["has_role", "has_format", "has_examples", "has_constraints", "has_steps", "imperative_start"]
        
        for feat in bool_features:
            success_rate = sum(1 for ep in successful if ep.features.get(feat)) / len(successful)
            fail_rate = sum(1 for ep in failed if ep.features.get(feat)) / len(failed) if failed else 0
            
            # Difference indicates predictive value
            patterns[feat] = success_rate - fail_rate
        
        return patterns
    
    def get_statistics(self, task_type: str) -> Dict[str, Any]:
        """Get summary statistics for a task type."""
        episodes = self._episodes.get(task_type.lower(), [])
        
        if not episodes:
            return {"total": 0}
        
        return {
            "total": len(episodes),
            "success": sum(1 for ep in episodes if ep.outcome == "success"),
            "failure": sum(1 for ep in episodes if ep.outcome == "failure"),
            "partial": sum(1 for ep in episodes if ep.outcome == "partial"),
            "avg_length": sum(len(ep.prompt) for ep in episodes) / len(episodes),
            "avg_score": sum(ep.score for ep in episodes if ep.score is not None) / max(1, sum(1 for ep in episodes if ep.score is not None)),
        }
    
    def save_to_storage(self) -> None:
        """Persist episodes to storage."""
        if not self._storage_path:
            return
        
        data = {}
        for task_type, episodes in self._episodes.items():
            data[task_type] = [
                {
                    "prompt": ep.prompt,
                    "task_type": ep.task_type,
                    "outcome": ep.outcome,
                    "notes": ep.notes,
                    "score": ep.score,
                    "context": ep.context,
                    "timestamp": ep.timestamp,
                    "features": ep.features,
                }
                for ep in episodes
            ]
        
        os.makedirs(os.path.dirname(self._storage_path), exist_ok=True)
        with open(self._storage_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def _load_from_storage(self) -> None:
        """Load episodes from storage."""
        try:
            with open(self._storage_path, 'r') as f:
                data = json.load(f)
            
            for task_type, episodes in data.items():
                for ep_data in episodes:
                    episode = PromptEpisode(**ep_data)
                    self._episodes[task_type].append(episode)
        except (json.JSONDecodeError, FileNotFoundError):
            pass
    
    def clear(self, task_type: Optional[str] = None) -> None:
        """Clear episodes, optionally for a specific task type."""
        if task_type:
            self._episodes[task_type.lower()] = []
        else:
            self._episodes.clear()
