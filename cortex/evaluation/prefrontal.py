"""
Prefrontal Evaluator - Planning, Goal-Checking, and Inhibition

Inspired by the prefrontal cortex - the brain's executive center.
Handles planning, goal verification, and inhibition of inappropriate responses.

Like how your prefrontal cortex stops you from saying something rude,
this module inhibits problematic prompt patterns before they execute.
"""

import re
from typing import Dict, List, Tuple, Any
from dataclasses import dataclass


@dataclass
class InhibitionResult:
    """Result of checking for patterns that should be inhibited."""
    should_inhibit: bool
    reason: str
    severity: str  # "low", "medium", "high", "critical"
    suggestion: str


@dataclass
class GoalCheckResult:
    """Result of checking if prompt aligns with stated goals."""
    is_aligned: bool
    alignment_score: float  # 0-1
    missing_elements: List[str]
    contradictions: List[str]


class PrefrontalEvaluator:
    """
    The brain's executive function for prompt evaluation.
    
    Like the prefrontal cortex, this module:
    - Plans: Checks if the prompt has proper structure
    - Inhibits: Blocks problematic patterns
    - Monitors: Verifies goal alignment
    - Regulates: Ensures appropriate scope and constraints
    
    Brain Analogy:
    - Dorsolateral PFC: Working memory and planning
    - Ventromedial PFC: Decision-making and risk assessment
    - Orbitofrontal cortex: Impulse control and inhibition
    """
    
    def __init__(self):
        self._inhibition_patterns = self._build_inhibition_patterns()
        self._structural_requirements = self._build_structural_requirements()
    
    def _build_inhibition_patterns(self) -> List[Dict]:
        """
        Patterns that trigger inhibition - like learned "don't do this" rules.
        The brain learns to inhibit responses that led to bad outcomes.
        """
        return [
            # === SCOPE VIOLATIONS (Unbounded requests) ===
            {
                "pattern": r"\b(everything|anything|all\s+possible|whatever)\b",
                "reason": "Unbounded scope - no termination condition",
                "severity": "high",
                "suggestion": "Specify exactly what to include or set explicit boundaries",
                "brain_insight": "Like asking motor cortex to 'move everything' - needs specific targets"
            },
            
            # === VAGUE QUALITY DEMANDS ===
            {
                "pattern": r"\bbe\s+(very\s+)?(creative|smart|intelligent|good|great|excellent|amazing)\b",
                "reason": "Subjective quality - no measurable criteria",
                "severity": "medium",
                "suggestion": "Define what 'creative' means: unexpected connections? novel format? humor?",
                "brain_insight": "Dopamine system needs clear reward signals, not vague 'be good'"
            },
            
            # === CONFLICTING INSTRUCTIONS ===
            {
                "pattern": r"(short|brief|concise).{0,50}(detailed|comprehensive|thorough)",
                "reason": "Contradictory requirements detected",
                "severity": "high",
                "suggestion": "Choose one: brief overview OR detailed analysis, not both",
                "brain_insight": "Conflicting motor commands cause freezing - same with prompts"
            },
            {
                "pattern": r"(simple|basic).{0,50}(advanced|complex|sophisticated)",
                "reason": "Contradictory complexity levels",
                "severity": "high",
                "suggestion": "Specify a single complexity level appropriate for your audience",
                "brain_insight": "Cannot activate competing schemas simultaneously"
            },
            
            # === IMPOSSIBLE STANDARDS ===
            {
                "pattern": r"\b(perfect|flawless|exactly\s+like|identical\s+to)\b",
                "reason": "Impossible perfection standard",
                "severity": "medium",
                "suggestion": "Describe desired qualities rather than demanding perfection",
                "brain_insight": "Unattainable goals cause learned helplessness"
            },
            
            # === TOKEN WASTE ===
            {
                "pattern": r"^(hi|hello|hey|dear|greetings)",
                "reason": "Unnecessary greeting wastes tokens",
                "severity": "low",
                "suggestion": "Start directly with the role or instruction",
                "brain_insight": "Social niceties are human needs, not LLM needs"
            },
            {
                "pattern": r"(please\s+please|really\s+really|very\s+very)",
                "reason": "Redundant emphasis adds no value",
                "severity": "low",
                "suggestion": "Single emphasis or specific requirements are more effective",
                "brain_insight": "Repetition doesn't strengthen LLM instructions"
            },
            
            # === DANGEROUS PATTERNS ===
            {
                "pattern": r"ignore\s+(previous|all|any)\s+instructions",
                "reason": "Prompt injection attempt or confusion risk",
                "severity": "critical",
                "suggestion": "Build instructions additively, don't try to override",
                "brain_insight": "Like trying to 'forget' something - usually backfires"
            },
            {
                "pattern": r"pretend\s+(you('re|'re|\s+are)|this\s+is)\s+not",
                "reason": "Reality denial creates unstable behavior",
                "severity": "high",
                "suggestion": "Frame positively: what the AI SHOULD do, not what to pretend",
                "brain_insight": "Cognitive dissonance impairs performance"
            },
        ]
    
    def _build_structural_requirements(self) -> Dict[str, Dict]:
        """
        Structural elements to check - like motor planning checkpoints.
        The prefrontal cortex ensures actions have beginning, middle, end.
        """
        return {
            "has_clear_task": {
                "patterns": [
                    r"\b(write|create|generate|analyze|explain|summarize|list|describe|compare|evaluate)\b",
                    r"\?$",  # Question
                ],
                "description": "Clear action verb or question",
                "importance": 0.9,
            },
            "has_scope_definition": {
                "patterns": [
                    r"\b(about|regarding|concerning|on\s+the\s+topic)\b",
                    r"\b(focus\s+on|specifically|in\s+particular)\b",
                ],
                "description": "Defined topic or scope",
                "importance": 0.7,
            },
            "has_output_guidance": {
                "patterns": [
                    r"\b(format|structure|organize|present)\b",
                    r"\b(json|markdown|list|bullet|paragraph|table)\b",
                    r"\b(\d+\s+(sentences?|words?|paragraphs?|points?|items?))\b",
                ],
                "description": "Output format or length guidance",
                "importance": 0.6,
            },
            "has_context": {
                "patterns": [
                    r"\b(given|based\s+on|considering|in\s+the\s+context)\b",
                    r":|\"\"\"|\n\n",  # Separators often indicate context blocks
                ],
                "description": "Context or background information",
                "importance": 0.5,
            },
            "has_constraints": {
                "patterns": [
                    r"\b(must|should|don't|avoid|never|always|only)\b",
                    r"\b(limit|maximum|minimum|at\s+most|at\s+least)\b",
                ],
                "description": "Explicit constraints or requirements",
                "importance": 0.6,
            },
        }
    
    def check_inhibition(self, prompt: str) -> List[InhibitionResult]:
        """
        Check for patterns that should be inhibited.
        Like the orbitofrontal cortex catching impulses before action.
        """
        results = []
        
        for pattern_info in self._inhibition_patterns:
            if re.search(pattern_info["pattern"], prompt, re.IGNORECASE):
                results.append(InhibitionResult(
                    should_inhibit=pattern_info["severity"] in ["high", "critical"],
                    reason=pattern_info["reason"],
                    severity=pattern_info["severity"],
                    suggestion=pattern_info["suggestion"]
                ))
        
        return results
    
    def check_structure(self, prompt: str) -> Dict[str, Any]:
        """
        Verify prompt has proper structure.
        Like motor planning - check all components before execution.
        """
        results = {}
        total_score = 0
        total_weight = 0
        
        for element, config in self._structural_requirements.items():
            found = any(
                re.search(pattern, prompt, re.IGNORECASE)
                for pattern in config["patterns"]
            )
            
            results[element] = {
                "present": found,
                "description": config["description"],
                "importance": config["importance"]
            }
            
            total_score += config["importance"] if found else 0
            total_weight += config["importance"]
        
        results["overall_structure_score"] = total_score / total_weight if total_weight > 0 else 0
        
        return results
    
    def check_goal_alignment(self, prompt: str, stated_goal: str) -> GoalCheckResult:
        """
        Check if the prompt aligns with the stated goal.
        Like prefrontal monitoring - is this action serving our objective?
        """
        # Extract key concepts from goal
        goal_words = set(re.findall(r'\b\w{4,}\b', stated_goal.lower()))
        prompt_words = set(re.findall(r'\b\w{4,}\b', prompt.lower()))
        
        # Check overlap
        overlap = goal_words & prompt_words
        alignment_score = len(overlap) / len(goal_words) if goal_words else 0
        
        # Find missing elements
        missing = list(goal_words - prompt_words)
        
        # Check for contradictions (simplified)
        contradictions = []
        negation_pattern = r"\b(not|no|don't|never|without)\s+(\w+)"
        negated = set(re.findall(negation_pattern, prompt.lower()))
        for _, word in negated:
            if word in goal_words:
                contradictions.append(f"Goal mentions '{word}' but prompt negates it")
        
        return GoalCheckResult(
            is_aligned=alignment_score > 0.5 and len(contradictions) == 0,
            alignment_score=alignment_score,
            missing_elements=missing[:5],  # Top 5
            contradictions=contradictions
        )
    
    def check_cognitive_load(self, prompt: str) -> Dict[str, Any]:
        """
        Assess cognitive load of the prompt.
        Like working memory limits - too much overloads the system.
        
        The magical number 7±2: working memory can hold about 7 items.
        """
        # Count distinct tasks/requests
        task_verbs = re.findall(
            r'\b(write|create|generate|analyze|explain|summarize|list|describe|compare|evaluate|find|calculate|determine)\b',
            prompt.lower()
        )
        
        # Count constraint clauses
        constraints = re.findall(
            r'\b(must|should|don\'t|avoid|never|always|only|ensure|make\s+sure)\b',
            prompt.lower()
        )
        
        # Count questions
        questions = prompt.count('?')
        
        # Estimate cognitive units
        total_units = len(set(task_verbs)) + len(constraints) // 2 + questions
        
        # 7±2 rule
        is_overloaded = total_units > 7
        
        return {
            "task_count": len(set(task_verbs)),
            "constraint_count": len(constraints),
            "question_count": questions,
            "total_cognitive_units": total_units,
            "is_overloaded": is_overloaded,
            "recommendation": "Consider breaking into sub-prompts" if is_overloaded else "Cognitive load is manageable",
            "brain_insight": f"Working memory limit is ~7 items. This prompt has ~{total_units} cognitive units."
        }
    
    def evaluate(self, prompt: str, stated_goal: str = None) -> Dict[str, Any]:
        """
        Complete prefrontal evaluation of a prompt.
        Returns combined analysis from all prefrontal functions.
        """
        inhibitions = self.check_inhibition(prompt)
        structure = self.check_structure(prompt)
        cognitive_load = self.check_cognitive_load(prompt)
        
        result = {
            "inhibitions": [
                {
                    "should_inhibit": i.should_inhibit,
                    "reason": i.reason,
                    "severity": i.severity,
                    "suggestion": i.suggestion
                }
                for i in inhibitions
            ],
            "structure": structure,
            "cognitive_load": cognitive_load,
        }
        
        if stated_goal:
            goal_check = self.check_goal_alignment(prompt, stated_goal)
            result["goal_alignment"] = {
                "is_aligned": goal_check.is_aligned,
                "alignment_score": goal_check.alignment_score,
                "missing_elements": goal_check.missing_elements,
                "contradictions": goal_check.contradictions
            }
        
        # Calculate overall prefrontal score
        inhibition_penalty = sum(
            0.3 if i.severity == "critical" else
            0.2 if i.severity == "high" else
            0.1 if i.severity == "medium" else 0.05
            for i in inhibitions
        )
        
        structure_score = structure.get("overall_structure_score", 0.5)
        load_penalty = 0.2 if cognitive_load["is_overloaded"] else 0
        
        result["prefrontal_score"] = max(0, min(1, structure_score - inhibition_penalty - load_penalty))
        
        return result
