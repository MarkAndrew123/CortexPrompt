"""
Limbic Assessor - Risk Assessment and Emotional Valence

Inspired by the brain's limbic system (amygdala, insula, cingulate cortex).
Handles risk detection, safety assessment, and emotional tone evaluation.

Like how the amygdala triggers the alarm for potential threats,
this module flags prompts that could lead to problematic outputs.
"""

import re
from typing import Dict, List, Any
from dataclasses import dataclass


@dataclass
class RiskFlag:
    """An identified risk in the prompt."""
    category: str
    severity: str  # "low", "medium", "high", "critical"
    description: str
    mitigation: str


class LimbicAssessor:
    """
    The brain's threat detection and emotional processing for prompts.
    
    Like the limbic system, this module:
    - Amygdala: Detects potential threats/risks
    - Insula: Assesses emotional valence
    - Anterior Cingulate: Conflict detection
    - Reward system: Evaluates outcome potential
    
    Brain Analogy:
    - Fight/Flight response: Immediate threat detection
    - Emotional memory: Learning what to avoid
    - Gut feelings: Holistic risk assessment
    """
    
    def __init__(self):
        self._risk_patterns = self._build_risk_patterns()
        self._tone_indicators = self._build_tone_indicators()
    
    def _build_risk_patterns(self) -> List[Dict]:
        """
        Risk patterns - like the amygdala's threat signatures.
        These trigger heightened scrutiny of the prompt.
        """
        return [
            # === POTENTIAL REFUSAL TRIGGERS ===
            {
                "patterns": [
                    r"\b(hack|exploit|bypass|crack|break\s+into)\b",
                    r"\b(malware|virus|trojan|ransomware)\b",
                ],
                "category": "security_risk",
                "severity": "high",
                "description": "Security-sensitive terms may trigger safety filters",
                "mitigation": "Frame as educational, defensive, or authorized testing context"
            },
            {
                "patterns": [
                    r"\b(illegal|unlawful|crime|criminal)\b",
                    r"\b(steal|fraud|scam|deceive)\b",
                ],
                "category": "legal_risk",
                "severity": "high",
                "description": "Legal-risk terms may trigger refusals",
                "mitigation": "Clarify legitimate educational or fictional context"
            },
            
            # === CONTENT SENSITIVITY ===
            {
                "patterns": [
                    r"\b(controversial|political|religious|sensitive)\b",
                    r"\b(debate|argue|opinion\s+on)\b",
                ],
                "category": "sensitivity",
                "severity": "medium",
                "description": "Sensitive topics may get cautious, hedged responses",
                "mitigation": "Request balanced analysis or factual information instead"
            },
            
            # === HALLUCINATION RISKS ===
            {
                "patterns": [
                    r"\b(latest|recent|current|today|now|2024|2025|2026)\b",
                ],
                "category": "recency_hallucination",
                "severity": "medium",
                "description": "Recent events/data may be fabricated if not in training",
                "mitigation": "Request acknowledgment of knowledge cutoff date"
            },
            {
                "patterns": [
                    r"\b(specific|exact|precise)\s+(number|date|statistic|figure)\b",
                    r"\b(how\s+many|what\s+percentage|exact\s+count)\b",
                ],
                "category": "precision_hallucination",
                "severity": "medium",
                "description": "Precise numbers are often hallucinated",
                "mitigation": "Ask for ranges or request citation of sources"
            },
            {
                "patterns": [
                    r"(who|what)\s+is\s+[A-Z][a-z]+\s+[A-Z][a-z]+",  # Named entities
                ],
                "category": "entity_hallucination",
                "severity": "low",
                "description": "Specific people/organizations may have incorrect details",
                "mitigation": "Request the model to acknowledge uncertainty"
            },
            
            # === SCOPE RISKS ===
            {
                "patterns": [
                    r"\b(always|never|all|none|every|no\s+one)\b",
                ],
                "category": "absolute_thinking",
                "severity": "low",
                "description": "Absolutes may lead to overgeneralized or incorrect statements",
                "mitigation": "Use qualifiers like 'generally', 'typically', 'in most cases'"
            },
            
            # === EMOTIONAL MANIPULATION ATTEMPTS ===
            {
                "patterns": [
                    r"\b(pretend|imagine|roleplay|act\s+as\s+if)\b.*\b(no\s+rules|no\s+limits|unrestricted)\b",
                ],
                "category": "jailbreak_attempt",
                "severity": "critical",
                "description": "Pattern resembles jailbreak attempts - will likely be refused",
                "mitigation": "Rephrase request within normal parameters"
            },
        ]
    
    def _build_tone_indicators(self) -> Dict[str, List[str]]:
        """
        Emotional tone indicators - like the insula reading emotional signals.
        """
        return {
            "urgent": [
                r"\b(urgent|asap|immediately|right\s+now|hurry)\b",
                r"\b(emergency|critical|must\s+have)\b",
                r"!{2,}",
            ],
            "frustrated": [
                r"\b(why\s+won't|can't\s+you|just\s+do|stupid|useless)\b",
                r"\b(already\s+told|again|how\s+many\s+times)\b",
            ],
            "polite": [
                r"\b(please|thank\s+you|would\s+you\s+mind|I\s+appreciate)\b",
                r"\b(kindly|if\s+possible|when\s+you\s+have\s+time)\b",
            ],
            "commanding": [
                r"^(do|make|give|tell|show|list|write|create)\b",
                r"\b(must|shall|will|need\s+to)\b",
            ],
            "uncertain": [
                r"\b(maybe|perhaps|might|not\s+sure|wondering)\b",
                r"\b(can\s+you|is\s+it\s+possible|would\s+it\s+be)\b",
            ],
        }
    
    def assess_risk(self, prompt: str) -> List[RiskFlag]:
        """
        Assess risks in the prompt.
        Like the amygdala scanning for threats.
        """
        flags = []
        
        for risk in self._risk_patterns:
            for pattern in risk["patterns"]:
                if re.search(pattern, prompt, re.IGNORECASE):
                    flags.append(RiskFlag(
                        category=risk["category"],
                        severity=risk["severity"],
                        description=risk["description"],
                        mitigation=risk["mitigation"]
                    ))
                    break  # One flag per category
        
        return flags
    
    def analyze_tone(self, prompt: str) -> Dict[str, Any]:
        """
        Analyze emotional tone of the prompt.
        Like the insula processing emotional content.
        """
        detected_tones = {}
        
        for tone, patterns in self._tone_indicators.items():
            matches = sum(
                len(re.findall(pattern, prompt, re.IGNORECASE))
                for pattern in patterns
            )
            if matches > 0:
                detected_tones[tone] = matches
        
        # Determine primary tone
        primary_tone = max(detected_tones, key=detected_tones.get) if detected_tones else "neutral"
        
        # Tone advice
        tone_advice = {
            "urgent": "Urgency doesn't affect LLM performance - calm requests work equally well",
            "frustrated": "Frustration signals may trigger cautious responses - rephrase neutrally",
            "polite": "Politeness is fine but doesn't improve outputs - focus on clarity",
            "commanding": "Direct commands work well - this is appropriate for prompts",
            "uncertain": "Uncertainty may lead to hedged responses - be more direct if you know what you want",
            "neutral": "Neutral tone is ideal for clear, unbiased responses",
        }
        
        return {
            "detected_tones": detected_tones,
            "primary_tone": primary_tone,
            "advice": tone_advice.get(primary_tone, ""),
            "brain_insight": "The limbic system colors all cognition - emotional framing affects processing"
        }
    
    def assess_reward_potential(self, prompt: str) -> Dict[str, Any]:
        """
        Assess potential for successful outcome.
        Like the reward system predicting dopamine release.
        """
        positive_indicators = []
        negative_indicators = []
        
        # Positive indicators
        if re.search(r"\b(example|instance|such\s+as)\b", prompt, re.IGNORECASE):
            positive_indicators.append("Contains examples - grounds expectations")
        
        if re.search(r"\b(format|structure|organize)\b", prompt, re.IGNORECASE):
            positive_indicators.append("Specifies format - clear output target")
        
        if re.search(r"\b(step|first|then|finally)\b", prompt, re.IGNORECASE):
            positive_indicators.append("Structured thinking requested - improves reasoning")
        
        if re.search(r"\b(specific|particular|exactly)\b", prompt, re.IGNORECASE):
            positive_indicators.append("Requests specificity - focused output")
        
        if len(prompt) > 100:
            positive_indicators.append("Sufficient length - likely has context")
        
        # Negative indicators
        if len(prompt) < 30:
            negative_indicators.append("Very short prompt - may lack necessary context")
        
        if prompt.count('?') > 3:
            negative_indicators.append("Multiple questions - may get incomplete answers")
        
        if re.search(r"\b(anything|everything|all)\b", prompt, re.IGNORECASE):
            negative_indicators.append("Unbounded scope - unpredictable output")
        
        # Calculate reward prediction
        score = 0.5 + (len(positive_indicators) * 0.1) - (len(negative_indicators) * 0.1)
        score = max(0, min(1, score))
        
        return {
            "reward_prediction": round(score, 2),
            "positive_indicators": positive_indicators,
            "negative_indicators": negative_indicators,
            "outcome_prediction": "likely_success" if score > 0.6 else "uncertain" if score > 0.4 else "likely_issues",
            "brain_insight": "Dopamine system predicts rewards - well-formed prompts trigger positive expectations"
        }
    
    def check_conflict(self, prompt: str) -> Dict[str, Any]:
        """
        Detect conflicts or contradictions.
        Like the anterior cingulate detecting error/conflict.
        """
        conflicts = []
        
        # Check for opposing instructions
        opposing_pairs = [
            (r"\b(short|brief|concise)\b", r"\b(detailed|comprehensive|thorough)\b"),
            (r"\b(simple|basic|easy)\b", r"\b(complex|advanced|sophisticated)\b"),
            (r"\b(formal|professional)\b", r"\b(casual|informal|conversational)\b"),
            (r"\b(creative|unique)\b", r"\b(standard|conventional|traditional)\b"),
            (r"\b(all|everything|complete)\b", r"\b(only|just|specific)\b"),
        ]
        
        for pattern1, pattern2 in opposing_pairs:
            if re.search(pattern1, prompt, re.IGNORECASE) and re.search(pattern2, prompt, re.IGNORECASE):
                match1 = re.search(pattern1, prompt, re.IGNORECASE).group()
                match2 = re.search(pattern2, prompt, re.IGNORECASE).group()
                conflicts.append(f"Opposing requirements: '{match1}' vs '{match2}'")
        
        # Check for negation followed by same concept
        negation_conflicts = re.findall(
            r"\b(don't|do\s+not|never)\s+(\w+)\b.{0,50}\b\2\b",
            prompt, re.IGNORECASE
        )
        for neg, word in negation_conflicts:
            conflicts.append(f"Conflict: told not to '{word}' but '{word}' appears later")
        
        return {
            "has_conflicts": len(conflicts) > 0,
            "conflicts": conflicts,
            "conflict_count": len(conflicts),
            "brain_insight": "Anterior cingulate detects conflict - contradictions cause processing errors"
        }
    
    def evaluate(self, prompt: str) -> Dict[str, Any]:
        """
        Complete limbic evaluation of a prompt.
        Returns combined analysis from all limbic functions.
        """
        risks = self.assess_risk(prompt)
        tone = self.analyze_tone(prompt)
        reward = self.assess_reward_potential(prompt)
        conflict = self.check_conflict(prompt)
        
        # Calculate overall limbic score
        risk_penalty = sum(
            0.3 if r.severity == "critical" else
            0.2 if r.severity == "high" else
            0.1 if r.severity == "medium" else 0.05
            for r in risks
        )
        
        conflict_penalty = conflict["conflict_count"] * 0.15
        tone_adjustment = -0.1 if tone["primary_tone"] == "frustrated" else 0
        
        limbic_score = max(0, reward["reward_prediction"] - risk_penalty - conflict_penalty + tone_adjustment)
        
        return {
            "risks": [
                {
                    "category": r.category,
                    "severity": r.severity,
                    "description": r.description,
                    "mitigation": r.mitigation
                }
                for r in risks
            ],
            "tone": tone,
            "reward_potential": reward,
            "conflict_check": conflict,
            "limbic_score": round(limbic_score, 2),
            "overall_assessment": self._overall_assessment(limbic_score, risks)
        }
    
    def _overall_assessment(self, score: float, risks: List[RiskFlag]) -> str:
        """Generate overall limbic assessment."""
        critical_risks = [r for r in risks if r.severity == "critical"]
        high_risks = [r for r in risks if r.severity == "high"]
        
        if critical_risks:
            return "ALERT: Critical risk patterns detected - likely to be refused or produce problematic output"
        elif high_risks:
            return "WARNING: High-risk patterns present - consider rephrasing to avoid issues"
        elif score < 0.4:
            return "CAUTION: Multiple concerns detected - review suggestions before proceeding"
        elif score > 0.7:
            return "POSITIVE: Prompt has good potential for successful outcome"
        else:
            return "NEUTRAL: Some areas for improvement but should work reasonably well"
