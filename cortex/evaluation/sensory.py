"""
Sensory Analyzer - Input Processing and Clarity Assessment

Inspired by the brain's sensory cortices that process incoming information.
Handles ambiguity detection, clarity assessment, and signal quality.

Like how the visual cortex detects edges, motion, and patterns,
this module detects clarity, structure, and coherence in prompts.
"""

import re
from typing import Dict, List, Any, Tuple
from dataclasses import dataclass
from collections import Counter


@dataclass
class AmbiguityFlag:
    """An identified ambiguity in the prompt."""
    text: str
    issue: str
    position: int
    suggestion: str


class SensoryAnalyzer:
    """
    The brain's sensory processing for prompt evaluation.
    
    Like sensory cortices, this module:
    - Detects signal clarity vs. noise
    - Identifies ambiguous elements
    - Assesses information coherence
    - Evaluates readability and parseability
    
    Brain Analogy:
    - Visual cortex: Pattern detection and segmentation
    - Auditory cortex: Filtering signal from noise (cocktail party effect)
    - Somatosensory: Precision of input signals
    """
    
    def __init__(self):
        self._ambiguous_terms = self._build_ambiguous_terms()
        self._pronoun_risks = self._build_pronoun_risks()
    
    def _build_ambiguous_terms(self) -> List[Dict]:
        """
        Terms that often introduce ambiguity - like fuzzy sensory input.
        The brain struggles with unclear signals; so do LLMs.
        """
        return [
            {
                "terms": ["it", "this", "that", "these", "those", "they", "them"],
                "type": "pronoun",
                "issue": "Pronoun without clear antecedent",
                "fix": "Replace with the specific noun it refers to"
            },
            {
                "terms": ["thing", "things", "stuff", "something"],
                "type": "vague_noun",
                "issue": "Vague noun - unclear what is meant",
                "fix": "Use specific, concrete nouns"
            },
            {
                "terms": ["good", "bad", "nice", "great", "better", "best"],
                "type": "subjective_quality",
                "issue": "Subjective quality without criteria",
                "fix": "Define measurable criteria for quality"
            },
            {
                "terms": ["etc", "and so on", "and more", "and others"],
                "type": "incomplete_list",
                "issue": "Incomplete enumeration",
                "fix": "List all items or use 'such as X, Y, and Z'"
            },
            {
                "terms": ["some", "many", "few", "several", "various"],
                "type": "vague_quantity",
                "issue": "Imprecise quantity",
                "fix": "Use specific numbers when possible"
            },
            {
                "terms": ["soon", "later", "recently", "quickly", "slowly"],
                "type": "vague_time",
                "issue": "Imprecise time reference",
                "fix": "Use specific timeframes or measurable durations"
            },
            {
                "terms": ["might", "maybe", "perhaps", "possibly", "could"],
                "type": "uncertainty_hedge",
                "issue": "Uncertainty marker - unclear if optional or required",
                "fix": "Be explicit: 'must', 'should', or 'optionally'"
            },
            {
                "terms": ["appropriate", "suitable", "proper", "right", "correct"],
                "type": "undefined_standard",
                "issue": "Standard not defined",
                "fix": "Define what makes something appropriate for this context"
            },
        ]
    
    def _build_pronoun_risks(self) -> Dict[str, str]:
        """Pronouns and their associated risks."""
        return {
            "it": "What does 'it' refer to?",
            "this": "What does 'this' refer to?",
            "that": "What does 'that' refer to?",
            "they": "Who are 'they'?",
            "them": "Who are 'them'?",
            "he": "Who is 'he'?",
            "she": "Who is 'she'?",
            "we": "Who is 'we'? (You and the AI? You and your team?)",
        }
    
    def detect_ambiguity(self, prompt: str) -> List[AmbiguityFlag]:
        """
        Detect ambiguous elements in the prompt.
        Like sensory cortex flagging unclear input for attention.
        """
        flags = []
        prompt_lower = prompt.lower()
        words = prompt_lower.split()
        
        for category in self._ambiguous_terms:
            for term in category["terms"]:
                # Find all occurrences
                pattern = r'\b' + re.escape(term) + r'\b'
                for match in re.finditer(pattern, prompt_lower):
                    # Check if it's at a risky position (start of sentence, after punctuation)
                    pos = match.start()
                    
                    flags.append(AmbiguityFlag(
                        text=term,
                        issue=category["issue"],
                        position=pos,
                        suggestion=category["fix"]
                    ))
        
        return flags
    
    def analyze_clarity(self, prompt: str) -> Dict[str, Any]:
        """
        Comprehensive clarity analysis.
        Like testing signal-to-noise ratio in sensory processing.
        """
        sentences = re.split(r'[.!?]+', prompt)
        sentences = [s.strip() for s in sentences if s.strip()]
        words = prompt.split()
        
        # Sentence complexity
        avg_sentence_length = len(words) / len(sentences) if sentences else 0
        
        # Word complexity (syllables approximation via length)
        complex_words = [w for w in words if len(w) > 10]
        complex_word_ratio = len(complex_words) / len(words) if words else 0
        
        # Readability metrics
        # Simplified Flesch-Kincaid approximation
        avg_syllables_per_word = sum(self._count_syllables(w) for w in words) / len(words) if words else 0
        readability_score = 206.835 - 1.015 * avg_sentence_length - 84.6 * avg_syllables_per_word
        readability_score = max(0, min(100, readability_score))  # Clamp to 0-100
        
        # Information density
        unique_words = set(w.lower() for w in words if len(w) > 2)
        vocabulary_richness = len(unique_words) / len(words) if words else 0
        
        return {
            "sentence_count": len(sentences),
            "word_count": len(words),
            "avg_sentence_length": round(avg_sentence_length, 1),
            "complex_word_ratio": round(complex_word_ratio, 3),
            "readability_score": round(readability_score, 1),
            "readability_level": self._readability_level(readability_score),
            "vocabulary_richness": round(vocabulary_richness, 3),
            "brain_insight": self._clarity_insight(readability_score, avg_sentence_length)
        }
    
    def _count_syllables(self, word: str) -> int:
        """Approximate syllable count."""
        word = word.lower()
        count = 0
        vowels = "aeiouy"
        prev_vowel = False
        
        for char in word:
            is_vowel = char in vowels
            if is_vowel and not prev_vowel:
                count += 1
            prev_vowel = is_vowel
        
        # Adjust for silent e
        if word.endswith('e') and count > 1:
            count -= 1
        
        return max(1, count)
    
    def _readability_level(self, score: float) -> str:
        """Convert Flesch score to readability level."""
        if score >= 90:
            return "Very Easy (5th grade)"
        elif score >= 80:
            return "Easy (6th grade)"
        elif score >= 70:
            return "Fairly Easy (7th grade)"
        elif score >= 60:
            return "Standard (8th-9th grade)"
        elif score >= 50:
            return "Fairly Difficult (10th-12th grade)"
        elif score >= 30:
            return "Difficult (College)"
        else:
            return "Very Difficult (Graduate)"
    
    def _clarity_insight(self, readability: float, avg_sentence: float) -> str:
        """Generate brain-inspired insight about clarity."""
        if readability < 30:
            return "Very complex language - like sensory overload, may cause processing errors"
        elif readability < 50:
            return "Moderate complexity - requires focused attention to parse"
        elif avg_sentence > 25:
            return "Long sentences strain working memory - consider breaking up"
        elif readability > 70:
            return "Clear and accessible - easy for the model to parse"
        else:
            return "Reasonable clarity - should be parseable without issues"
    
    def check_coherence(self, prompt: str) -> Dict[str, Any]:
        """
        Check logical coherence of the prompt.
        Like how the brain integrates information across regions.
        """
        sentences = re.split(r'[.!?]+', prompt)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        issues = []
        
        # Check for topic shifts
        if len(sentences) > 2:
            # Simple coherence check: look for connecting words
            connecting_words = ["however", "therefore", "thus", "moreover", "additionally", 
                              "furthermore", "consequently", "also", "then", "next"]
            has_connections = any(
                any(conn in sent.lower() for conn in connecting_words)
                for sent in sentences[1:]
            )
            
            if not has_connections and len(sentences) > 3:
                issues.append("Multiple sentences without explicit connections - coherence may suffer")
        
        # Check for consistent voice
        passive_count = len(re.findall(r'\b(is|are|was|were|be|been|being)\s+\w+ed\b', prompt))
        active_verbs = len(re.findall(r'\b(I|you|we|he|she|it|they)\s+\w+', prompt))
        
        if passive_count > 3 and active_verbs > 3:
            issues.append("Mixed active/passive voice - may create parsing ambiguity")
        
        # Check for question/instruction clarity
        has_question = '?' in prompt
        has_instruction = bool(re.search(r'\b(write|create|generate|analyze|explain)\b', prompt.lower()))
        
        if has_question and has_instruction:
            issues.append("Mixed question and instruction format - clarify which is primary")
        
        coherence_score = 1.0 - (len(issues) * 0.15)
        
        return {
            "coherence_score": max(0, round(coherence_score, 2)),
            "issues": issues,
            "sentence_count": len(sentences),
            "brain_insight": "Coherence is like neural binding - elements must connect to form a unified percept"
        }
    
    def analyze_signal_noise(self, prompt: str) -> Dict[str, Any]:
        """
        Analyze signal-to-noise ratio in the prompt.
        Like the cocktail party effect - how much useful signal vs. noise?
        """
        words = prompt.split()
        
        # Noise words (add little information)
        noise_words = {"the", "a", "an", "is", "are", "was", "were", "be", "been", "being",
                      "have", "has", "had", "do", "does", "did", "will", "would", "could",
                      "should", "may", "might", "must", "shall", "can", "need", "dare",
                      "ought", "used", "to", "of", "in", "for", "on", "with", "at", "by",
                      "from", "up", "about", "into", "over", "after", "please", "just",
                      "really", "very", "quite", "rather"}
        
        noise_count = sum(1 for w in words if w.lower() in noise_words)
        signal_count = len(words) - noise_count
        
        # Filler phrases
        filler_patterns = [
            r"I would like you to",
            r"Could you please",
            r"I want you to",
            r"Please help me",
            r"I need you to",
            r"Can you",
            r"Would you mind",
        ]
        
        filler_count = sum(
            len(re.findall(pattern, prompt, re.IGNORECASE))
            for pattern in filler_patterns
        )
        
        snr = signal_count / noise_count if noise_count > 0 else signal_count
        
        return {
            "signal_words": signal_count,
            "noise_words": noise_count,
            "filler_phrases": filler_count,
            "signal_to_noise_ratio": round(snr, 2),
            "efficiency": round(signal_count / len(words) if words else 0, 2),
            "optimization_potential": "high" if filler_count > 2 or snr < 2 else "low",
            "brain_insight": "Like the cocktail party effect - focus on signal, filter out noise for clarity"
        }
    
    def evaluate(self, prompt: str) -> Dict[str, Any]:
        """
        Complete sensory evaluation of a prompt.
        Returns combined analysis from all sensory functions.
        """
        ambiguities = self.detect_ambiguity(prompt)
        clarity = self.analyze_clarity(prompt)
        coherence = self.check_coherence(prompt)
        signal_noise = self.analyze_signal_noise(prompt)
        
        # Calculate overall sensory score
        ambiguity_penalty = min(0.5, len(ambiguities) * 0.05)
        clarity_component = clarity["readability_score"] / 100 * 0.3
        coherence_component = coherence["coherence_score"] * 0.3
        snr_component = min(1, signal_noise["signal_to_noise_ratio"] / 5) * 0.2
        
        sensory_score = max(0, clarity_component + coherence_component + snr_component - ambiguity_penalty)
        
        return {
            "ambiguities": [
                {
                    "text": a.text,
                    "issue": a.issue,
                    "position": a.position,
                    "suggestion": a.suggestion
                }
                for a in ambiguities[:10]  # Limit to top 10
            ],
            "clarity": clarity,
            "coherence": coherence,
            "signal_noise": signal_noise,
            "sensory_score": round(sensory_score, 2),
            "top_issues": self._prioritize_issues(ambiguities, clarity, coherence)
        }
    
    def _prioritize_issues(self, ambiguities: List, clarity: Dict, coherence: Dict) -> List[str]:
        """Prioritize the most important issues to address."""
        issues = []
        
        if clarity["readability_score"] < 40:
            issues.append("Prompt is very complex - simplify language")
        
        if len(ambiguities) > 5:
            issues.append(f"Found {len(ambiguities)} ambiguous terms - clarify key references")
        
        issues.extend(coherence["issues"][:2])
        
        # Count pronouns without apparent antecedents
        pronoun_issues = [a for a in ambiguities if "pronoun" in a.issue.lower()]
        if len(pronoun_issues) > 2:
            issues.append("Multiple pronouns may cause reference confusion")
        
        return issues[:5]  # Top 5 issues
