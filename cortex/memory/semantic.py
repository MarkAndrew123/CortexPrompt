"""
Semantic Memory - "What I Know"

Inspired by the brain's semantic memory system in the temporal lobe.
Stores declarative knowledge about prompt engineering - facts, rules,
and principles that are true regardless of specific experiences.

Like how you know "fire is hot" without recalling a specific burn,
this module knows "vague prompts produce vague outputs" as a general truth.
"""

from typing import Dict, List, Optional
from dataclasses import dataclass, field


@dataclass
class PromptPrinciple:
    """A fundamental principle about prompt engineering."""
    name: str
    description: str
    brain_analogy: str
    check_function: str  # Name of method to call for checking
    weight: float = 1.0  # Importance weight (0-1)


class SemanticMemory:
    """
    The brain's knowledge base about prompt engineering.
    
    Like semantic memory in humans, this stores general truths
    that don't depend on specific episodes or experiences.
    
    Brain Analogy:
    - Temporal lobe stores "what" knowledge
    - Facts are retrieved instantly, without conscious effort
    - Knowledge is organized in associative networks
    """
    
    def __init__(self):
        self._principles = self._build_knowledge_base()
        self._task_knowledge = self._build_task_knowledge()
        self._anti_patterns = self._build_anti_patterns()
    
    def _build_knowledge_base(self) -> Dict[str, PromptPrinciple]:
        """
        Core principles extracted from prompt engineering research.
        Each principle has a brain analogy to help understanding.
        """
        return {
            # === STRUCTURE PRINCIPLES (Prefrontal-like) ===
            "role_clarity": PromptPrinciple(
                name="Role Clarity",
                description="Defining who the AI should act as provides behavioral anchoring",
                brain_analogy="Like the prefrontal cortex setting context for task execution",
                check_function="check_role_definition"
            ),
            "task_specificity": PromptPrinciple(
                name="Task Specificity",
                description="Specific instructions produce specific outputs",
                brain_analogy="Motor cortex needs precise signals to produce precise movements",
                check_function="check_task_clarity"
            ),
            "output_format": PromptPrinciple(
                name="Output Format",
                description="Explicit format requirements reduce ambiguity",
                brain_analogy="Like providing a template for the motor system to follow",
                check_function="check_format_specification"
            ),
            "constraint_definition": PromptPrinciple(
                name="Constraint Definition",
                description="Boundaries prevent unwanted behaviors",
                brain_analogy="Inhibitory neurons prevent inappropriate actions",
                check_function="check_constraints"
            ),
            
            # === COGNITIVE LOAD PRINCIPLES (Working Memory-like) ===
            "cognitive_chunking": PromptPrinciple(
                name="Cognitive Chunking",
                description="Breaking complex tasks into steps mirrors working memory limits",
                brain_analogy="Working memory holds ~7 items; chunking helps manage complexity",
                check_function="check_chunking"
            ),
            "information_ordering": PromptPrinciple(
                name="Information Ordering",
                description="Important information should come first or last (primacy/recency)",
                brain_analogy="Primacy and recency effects in memory encoding",
                check_function="check_ordering"
            ),
            
            # === CLARITY PRINCIPLES (Sensory Processing-like) ===
            "ambiguity_avoidance": PromptPrinciple(
                name="Ambiguity Avoidance",
                description="Ambiguous inputs create ambiguous processing",
                brain_analogy="Sensory cortex struggles with noisy, unclear signals",
                check_function="check_ambiguity"
            ),
            "context_sufficiency": PromptPrinciple(
                name="Context Sufficiency",
                description="Provide enough context for the task at hand",
                brain_analogy="Decision-making requires adequate sensory input",
                check_function="check_context"
            ),
            
            # === GOAL PRINCIPLES (Reward System-like) ===
            "success_criteria": PromptPrinciple(
                name="Success Criteria",
                description="Define what success looks like",
                brain_analogy="Dopamine system needs clear reward signals to optimize behavior",
                check_function="check_success_criteria"
            ),
            "example_grounding": PromptPrinciple(
                name="Example Grounding",
                description="Examples ground abstract concepts in concrete instances",
                brain_analogy="Learning from examples activates mirror neurons and episodic memory",
                check_function="check_examples"
            ),
        }
    
    def _build_task_knowledge(self) -> Dict[str, Dict]:
        """
        Knowledge about specific task types.
        Like categorical knowledge in the brain - "a dog is an animal".
        """
        return {
            "summarization": {
                "required_elements": ["source_material", "length_constraint", "focus_areas"],
                "common_pitfalls": ["no_length_specified", "vague_focus"],
                "optimal_patterns": ["specify_audience", "define_key_points", "set_format"],
            },
            "code_generation": {
                "required_elements": ["language", "functionality", "constraints"],
                "common_pitfalls": ["no_error_handling_spec", "missing_edge_cases"],
                "optimal_patterns": ["include_examples", "specify_style", "define_interfaces"],
            },
            "analysis": {
                "required_elements": ["subject", "analysis_dimensions", "output_format"],
                "common_pitfalls": ["too_broad_scope", "unclear_criteria"],
                "optimal_patterns": ["structured_output", "specific_questions", "comparison_framework"],
            },
            "creative_writing": {
                "required_elements": ["genre", "tone", "length"],
                "common_pitfalls": ["insufficient_constraints", "conflicting_style_cues"],
                "optimal_patterns": ["provide_examples", "define_voice", "set_boundaries"],
            },
            "question_answering": {
                "required_elements": ["question", "context", "answer_format"],
                "common_pitfalls": ["ambiguous_question", "missing_context"],
                "optimal_patterns": ["structured_response", "cite_sources", "handle_uncertainty"],
            },
            "instruction_following": {
                "required_elements": ["clear_steps", "expected_output", "error_handling"],
                "common_pitfalls": ["vague_steps", "no_success_criteria"],
                "optimal_patterns": ["numbered_steps", "checkpoints", "examples"],
            },
        }
    
    def _build_anti_patterns(self) -> List[Dict]:
        """
        Known anti-patterns to avoid - like the brain's aversion learning.
        These are "burned in" from collective experience.
        """
        return [
            {
                "pattern": r"(do\s+)?(anything|everything|whatever)",
                "issue": "Unbounded scope - the brain's decision system needs constraints",
                "severity": "high",
                "suggestion": "Specify exactly what actions/topics to cover"
            },
            {
                "pattern": r"be\s+(creative|smart|intelligent|good)",
                "issue": "Subjective quality - no clear target for the reward system",
                "severity": "medium",
                "suggestion": "Define measurable criteria for what 'creative' means"
            },
            {
                "pattern": r"as\s+much\s+as\s+possible",
                "issue": "No termination condition - like a feedback loop without dampening",
                "severity": "medium",
                "suggestion": "Set specific limits (e.g., '5 examples', '200 words')"
            },
            {
                "pattern": r"\betc\.?\b",
                "issue": "Incomplete instruction - sensory system gets truncated input",
                "severity": "low",
                "suggestion": "List all items explicitly or use 'such as X, Y, and Z'"
            },
            {
                "pattern": r"^(hi|hello|hey|please)\b",
                "issue": "Token waste - greetings add noise, not signal",
                "severity": "low",
                "suggestion": "Start directly with the instruction or role"
            },
            {
                "pattern": r"don'?t\s+.*\s+and\s+don'?t",
                "issue": "Negative framing overload - inhibition is cognitively expensive",
                "severity": "medium",
                "suggestion": "Reframe as positive instructions: 'Do X instead of Y'"
            },
            {
                "pattern": r"(perfectly|exactly|precisely)\s+like",
                "issue": "Impossible standard - sets up for failure/frustration",
                "severity": "medium",
                "suggestion": "Describe desired qualities rather than demanding perfection"
            },
            {
                "pattern": r"I\s+(want|need|would\s+like)\s+you\s+to",
                "issue": "Indirect framing - adds processing overhead",
                "severity": "low",
                "suggestion": "Use direct imperatives: 'Analyze X' instead of 'I want you to analyze X'"
            },
        ]
    
    def get_principles(self) -> Dict[str, PromptPrinciple]:
        """Retrieve all known principles."""
        return self._principles
    
    def get_task_knowledge(self, task_type: str) -> Optional[Dict]:
        """
        Retrieve knowledge about a specific task type.
        Like categorical retrieval in semantic memory.
        """
        return self._task_knowledge.get(task_type.lower())
    
    def get_all_task_types(self) -> List[str]:
        """List all known task types."""
        return list(self._task_knowledge.keys())
    
    def get_anti_patterns(self) -> List[Dict]:
        """Retrieve all known anti-patterns."""
        return self._anti_patterns
    
    def add_principle(self, key: str, principle: PromptPrinciple) -> None:
        """
        Add a new principle to the knowledge base.
        Like forming new semantic memories through learning.
        """
        self._principles[key] = principle
    
    def add_task_knowledge(self, task_type: str, knowledge: Dict) -> None:
        """Add knowledge about a new task type."""
        self._task_knowledge[task_type.lower()] = knowledge

    def get_all_rules(self) -> Dict[str, List[str]]:
        """
        Aggregate all semantic knowledge into a readable format.
        Useful for teaching the user about prompt engineering.
        """
        all_rules = {}
        
        # 1. Principles
        all_rules["principles"] = [
            f"{p.name}: {p.description}" 
            for p in self._principles.values()
        ]
        
        # 2. Anti-patterns
        all_rules["anti_patterns"] = [
            f"Avoid '{p['pattern']}': {p['issue']}" 
            for p in self._anti_patterns
        ]
        
        # 3. Task Specifics
        all_rules["task_patterns"] = []
        for task, data in self._task_knowledge.items():
            patterns = ", ".join(data.get("optimal_patterns", [])).replace("_", " ")
            all_rules["task_patterns"].append(f"{task.title()}: Use {patterns}")
            
        return all_rules
