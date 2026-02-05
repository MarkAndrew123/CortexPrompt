"""
Relevance Filter

Implements algorithms to score relevance between a prompt/context
and stored memories/templates.
"""

from typing import Set, List, Dict, Any

class RelevanceFilter:
    """
    Scores relevance of inputs against stored memories.
    Uses keyword matching and Jaccard similarity.
    """
    
    @staticmethod
    def extract_keywords(text: str) -> Set[str]:
        """Extract significant keywords from text."""
        # Simple stopword filtering for now
        stopwords = {
            "a", "an", "the", "in", "on", "at", "to", "for", "of", "with",
            "is", "are", "was", "were", "be", "been", "being",
            "and", "or", "but", "so", "if", "then", "else",
            "i", "you", "he", "she", "it", "we", "they",
            "this", "that", "these", "those"
        }
        
        words = text.lower().replace(".", " ").replace(",", " ").split()
        return {w for w in words if w not in stopwords and len(w) > 2}
    
    @classmethod
    def calculate_similarity(cls, text1: str, text2: str) -> float:
        """
        Calculate Jaccard similarity coefficient between two texts.
        Returns 0.0 to 1.0.
        """
        set1 = cls.extract_keywords(text1)
        set2 = cls.extract_keywords(text2)
        
        if not set1 or not set2:
            return 0.0
            
        intersection = len(set1.intersection(set2))
        union = len(set1.union(set2))
        
        return intersection / union if union > 0 else 0.0
    
    @classmethod
    def filter_memories(
        cls, 
        query: str, 
        memories: List[Dict[str, Any]], 
        threshold: float = 0.1,
        get_text_fn: callable = lambda x: str(x)
    ) -> List[Dict[str, Any]]:
        """
        Filter a list of memories for relevance to the query.
        
        Args:
            query: The search query (current prompt/context)
            memories: List of memory items
            threshold: Minimum similarity score to include
            get_text_fn: Function to extract text from a memory item
            
        Returns:
            List of memory items with attached 'relevance_score'
        """
        results = []
        
        for mem in memories:
            text = get_text_fn(mem)
            score = cls.calculate_similarity(query, text)
            
            if score >= threshold:
                # Create copy to avoid mutating original
                mem_with_score = mem.copy() if isinstance(mem, dict) else {"item": mem}
                mem_with_score["relevance_score"] = score
                results.append(mem_with_score)
                
        # Sort by relevance (descending)
        results.sort(key=lambda x: x["relevance_score"], reverse=True)
        return results
