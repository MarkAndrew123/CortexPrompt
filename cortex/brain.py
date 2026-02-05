"""
PromptBrain - The Central Nervous System

This is the main interface to the CortexPrompt package.
Like the brain integrating all its regions into unified behavior,
PromptBrain provides a simple API while orchestrating complex analysis.

Usage:
    brain = PromptBrain()
    
    # Evaluate a prompt
    analysis = brain.evaluate("Your prompt here")
    
    # Get suggestions for improvement
    suggestions = brain.suggest("summarization")
    
    # Learn from outcomes
    brain.learn(prompt="...", task_type="summarization", outcome="success")
"""

from typing import Dict, Any, Optional, List
from pathlib import Path
import os

from .memory import SemanticMemory, ProceduralMemory, EpisodicMemory
from .evaluation import UnifiedAnalyzer


class PromptBrain:
    """
    The central nervous system for prompt engineering.
    
    Integrates:
    - Memory systems (semantic, procedural, episodic)
    - Evaluation systems (prefrontal, sensory, limbic)
    - Learning & adaptation
    
    Brain Analogy:
    This is like the whole brain working together:
    - Memory informs current decisions
    - Analysis evaluates input quality
    - Learning improves over time
    """
    
    def __init__(self, storage_dir: Optional[str] = None, auto_connect_llm: bool = True):
        """
        Initialize the PromptBrain.
        
        Args:
            storage_dir: Optional directory for persistent storage.
                        If provided, memories will persist across sessions.
            auto_connect_llm: If True (default), automatically connects to LLM
                             for enhanced features. Set to False for offline use.
        """
        self._storage_dir = storage_dir
        
        # Initialize memory systems
        self.semantic = SemanticMemory()
        
        procedural_path = None
        episodic_path = None
        if storage_dir:
            os.makedirs(storage_dir, exist_ok=True)
            procedural_path = os.path.join(storage_dir, "procedural_memory.json")
            episodic_path = os.path.join(storage_dir, "episodic_memory.json")
        
        self.procedural = ProceduralMemory(storage_path=procedural_path)
        self.episodic = EpisodicMemory(storage_path=episodic_path)
        
        # Initialize Attention System (Phase 3)
        from .attention import FocusManager
        self.attention = FocusManager(memory_systems={
            "semantic": self.semantic,
            "procedural": self.procedural,
            "episodic": self.episodic
        })
        
        # Initialize analyzer
        self.analyzer = UnifiedAnalyzer()
        
        # LLM connection
        self._llm = None
        
        # Auto-connect to LLM for enhanced features
        if auto_connect_llm:
            self._auto_connect()
            
    def set_focus(self, context: str) -> None:
        """
        Set the brain's current attention focus.
        
        Args:
            context: Description of current task (e.g. "python security")
        """
        self.attention.set_context(context)
        
    def evaluate(self, prompt: str, goal: str = None) -> Dict[str, Any]:
        """
        Evaluate a prompt using all brain regions.
        
        Args:
            prompt: The prompt to evaluate
            goal: Optional description of what the prompt should achieve
            
        Returns:
            Comprehensive evaluation including:
            - Scores from each brain region
            - Integrated overall score
            - Prioritized suggestions
            - Brain-inspired insights
        """
        # 1. Retrieve relevant memories (Attention Layer)
        relevant_context = self.attention.get_relevant_memories(prompt)
        
        # 2. Run Analysis
        analysis = self.analyzer.analyze(prompt, goal)
        
        # 3. Augment with relevant memories
        if relevant_context["episodic"]:
            analysis["relevant_past_experience"] = relevant_context["episodic"][:3]
            
        if relevant_context["procedural"]:
            analysis["relevant_templates"] = relevant_context["procedural"][:3]
        
        # Add similar past experiences if available (Legacy fallback)
        if "relevant_past_experience" not in analysis:
            similar_episodes = self.episodic.recall_similar(prompt, "general", limit=3)
            if similar_episodes:
                analysis["similar_past_prompts"] = [
                    {
                        "outcome": e.outcome if hasattr(e, 'outcome') else e.get("outcome"),
                        "notes": e.notes if hasattr(e, 'notes') else e.get("notes"),
                        "similarity_hint": "Similar structure/features"
                    }
                    for e in similar_episodes
                ]
                
        return analysis
    
    def quick_check(self, prompt: str) -> Dict[str, Any]:
        """
        Fast check for critical issues only.
        Like a quick gut reaction before deep analysis.
        
        Returns:
            pass: bool - Whether the prompt passes quick checks
            critical_issues: list - Any critical issues found
        """
        return self.analyzer.quick_check(prompt)
    
    def suggest(self, task_type: str, **variables) -> str:
        """
        Suggest a prompt template for a task type.
        
        Args:
            task_type: Type of task (e.g., "summarization", "code_generation")
            **variables: Variables to fill in the template
            
        Returns:
            A filled prompt template, or template with placeholders if 
            variables not provided
        """
        template = self.procedural.get_template(task_type)
        
        if template:
            if variables:
                return self.procedural.fill_template(template, **variables)
            else:
                return template.template
        
        # Fall back to semantic knowledge about the task
        task_knowledge = self.semantic.get_task_knowledge(task_type)
        if task_knowledge:
            required = task_knowledge.get("required_elements", [])
            return f"For {task_type}, ensure you include: {', '.join(required)}"
        
        return f"No template found for '{task_type}'. Available types: {', '.join(self.semantic.get_all_task_types())}"
    
    def get_template(self, task_type: str, template_name: str = None):
        """
        Get a specific template object.
        
        Args:
            task_type: Type of task
            template_name: Specific template name (optional)
            
        Returns:
            PromptTemplate object or None
        """
        return self.procedural.get_template(task_type, template_name)
    
    def list_templates(self, task_type: str = None) -> List[Dict]:
        """
        List available templates.
        
        Args:
            task_type: Filter by task type (optional)
            
        Returns:
            List of template summaries
        """
        if task_type:
            templates = self.procedural.get_templates_for_task(task_type)
        else:
            templates = []
            for tt in self.semantic.get_all_task_types():
                templates.extend(self.procedural.get_templates_for_task(tt))
            # Also add general templates
            templates.extend(self.procedural.get_templates_for_task("general"))
        
        return [
            {
                "name": t.name,
                "task_type": t.task_type,
                "description": t.description,
                "variables": t.variables,
                "success_rate": t.success_rate,
                "brain_insight": t.brain_insight
            }
            for t in templates
        ]
    
    def learn(
        self, 
        prompt: str, 
        outcome: str,
        task_type: str = "general",
        notes: str = "",
        score: float = None,
        **kwargs
    ) -> None:
        """
        Learn from a prompt experience.
        
        Args:
            prompt: The prompt that was used
            outcome: "success", "failure", or "partial"
            task_type: Type of task (default: "general")
            notes: Optional notes about what worked/didn't
            score: Optional quality score (0-1)
            **kwargs: Additional context (e.g. context="security")
        """
        # Record the episode
        self.episodic.record(
            prompt=prompt,
            task_type=task_type,
            outcome=outcome,
            notes=notes,
            score=score,
            **kwargs
        )
        
        # Update procedural memory if a template was used
        template = self.procedural.get_template(task_type)
        if template and self._is_template_match(prompt, template.template):
            self.procedural.record_usage(template, success=(outcome == "success"))
    
    def _is_template_match(self, prompt: str, template: str) -> bool:
        """Check if a prompt was derived from a template."""
        # Simple heuristic: check if key structural elements match
        template_structure = template[:100].lower()
        prompt_structure = prompt[:100].lower()
        
        # Count matching words
        template_words = set(template_structure.split()[:10])
        prompt_words = set(prompt_structure.split()[:10])
        
        overlap = len(template_words & prompt_words)
        return overlap > 3
    
    def get_success_patterns(self, task_type: str) -> Dict[str, float]:
        """
        Get learned patterns that correlate with success.
        
        Args:
            task_type: Type of task to analyze
            
        Returns:
            Dict of feature names to their success correlation
        """
        return self.episodic.get_success_patterns(task_type)
    
    def get_statistics(self, task_type: str) -> Dict[str, Any]:
        """
        Get statistics for a task type.
        
        Args:
            task_type: Type of task
            
        Returns:
            Statistics including total prompts, success rate, etc.
        """
        return self.episodic.get_statistics(task_type)
    
    def get_anti_patterns(self) -> List[Dict]:
        """
        Get known anti-patterns to avoid.
        
        Returns:
            List of anti-patterns with issues and suggestions
        """
        return self.semantic.get_anti_patterns()
    
    def get_principles(self) -> Dict[str, Any]:
        """
        Get prompt engineering principles.
        
        Returns:
            Dict of principles with brain analogies
        """
        principles = self.semantic.get_principles()
        return {
            key: {
                "name": p.name,
                "description": p.description,
                "brain_analogy": p.brain_analogy
            }
            for key, p in principles.items()
        }
    
    def improve(self, prompt: str, task_type: str = "general") -> Dict[str, Any]:
        """
        Suggest improvements for a prompt.
        
        Args:
            prompt: The prompt to improve
            task_type: Type of task (for context-specific suggestions)
            
        Returns:
            Evaluation with specific improvement suggestions
        """
        # Get full evaluation
        eval_result = self.evaluate(prompt)
        
        # Get task-specific knowledge
        task_knowledge = self.semantic.get_task_knowledge(task_type)
        
        # Get success patterns from past experiences
        success_patterns = self.get_success_patterns(task_type)
        
        improvements = {
            "current_score": eval_result["integrated_score"],
            "grade": eval_result["grade"],
            "suggestions": eval_result["top_suggestions"],
            "task_specific_tips": [],
            "pattern_recommendations": []
        }
        
        # Add task-specific tips
        if task_knowledge:
            missing = []
            for element in task_knowledge.get("required_elements", []):
                if element.lower() not in prompt.lower():
                    missing.append(element)
            
            if missing:
                improvements["task_specific_tips"].append(
                    f"For {task_type}, consider adding: {', '.join(missing)}"
                )
            
            for pitfall in task_knowledge.get("common_pitfalls", []):
                improvements["task_specific_tips"].append(
                    f"Common pitfall to avoid: {pitfall}"
                )
        
        # Add pattern-based recommendations
        for pattern, correlation in success_patterns.items():
            if correlation > 0.2:
                improvements["pattern_recommendations"].append(
                    f"Successful prompts tend to have: {pattern.replace('_', ' ')}"
                )
        
        return improvements
    
    # === LLM Integration ===
    
    def _auto_connect(self) -> None:
        """
        Automatically connect to LLM using default configuration.
        """
        try:
            from . import config
            provider = config.get_provider()
            api_key = config.get_api_key()
            
            if provider == "groq" and not api_key:
                # Try fallback if available (handled in config)
                pass 
                
            self.connect_llm(
                provider=provider,
                api_key=api_key,
                model=config.get_model()
            )
        except Exception:
            self._llm = None
    
    def connect_llm(
        self, 
        provider: str, 
        api_key: str = None,
        model: str = None,
        **kwargs
    ) -> None:
        """
        Connect an LLM provider.
        Supported: gemini, groq, deepseek, openai
        """
        provider = provider.lower()
        
        if provider == "gemini":
            from .llm.gemini import GeminiProvider
            self._llm = GeminiProvider(api_key=api_key, model=model or "gemini-1.5-flash", **kwargs)
            
        elif provider == "groq":
            from .llm.groq_provider import GroqProvider
            self._llm = GroqProvider(api_key=api_key, model=model or "llama-3.3-70b-versatile", **kwargs)
            
        elif provider == "deepseek":
            from .llm.deepseek import DeepSeekProvider
            self._llm = DeepSeekProvider(api_key=api_key, model=model or "deepseek-chat", **kwargs)
            
        else:
            raise ValueError(f"Unknown provider: {provider}")
        
        print(f"✓ Connected to {self._llm.provider_name} ({self._llm.model_name})")
    
    def is_llm_connected(self) -> bool:
        """Check if an LLM is connected."""
        return self._llm is not None
    
    def deep_evaluate(self, prompt: str) -> Dict[str, Any]:
        """
        Deep evaluation using connected LLM.
        
        Combines rule-based analysis with LLM-powered semantic understanding.
        Catches issues that rules can't detect (contradictions, unclear intent, etc.)
        
        Requires connect_llm() to be called first.
        """
        if not self._llm:
            raise RuntimeError(
                "No LLM connected. Use connect_llm() first, or use "
                "evaluate() for rule-based analysis."
            )
        
        # Get rule-based analysis first
        rule_analysis = self.evaluate(prompt)
        
        # Get LLM-powered analysis
        llm_analysis = self._llm.analyze_prompt(prompt)
        
        # Combine the analyses
        combined = {
            "rule_based": {
                "score": rule_analysis["integrated_score"],
                "grade": rule_analysis["grade"],
                "suggestions": rule_analysis["top_suggestions"]
            },
            "llm_powered": llm_analysis,
            "combined_score": self._combine_scores(rule_analysis, llm_analysis),
            "summary": self._generate_combined_summary(rule_analysis, llm_analysis)
        }
        
        return combined
    
    def _combine_scores(self, rule_analysis: Dict, llm_analysis: Dict) -> float:
        """Combine rule-based and LLM scores."""
        rule_score = rule_analysis.get("integrated_score", 0.5)
        llm_score = llm_analysis.get("overall_score", 0.5)
        
        # Weight: 40% rules, 60% LLM (LLM catches more nuance)
        return round(rule_score * 0.4 + llm_score * 0.6, 2)
    
    def _generate_combined_summary(self, rule_analysis: Dict, llm_analysis: Dict) -> str:
        """Generate a summary combining both analyses."""
        rule_grade = rule_analysis.get("grade", "?")
        llm_issues = llm_analysis.get("issues", [])
        
        if llm_analysis.get("error"):
            return f"Rule-based grade: {rule_grade}. LLM analysis failed: {llm_analysis['error']}"
        
        num_issues = len(llm_issues)
        return f"Rule-based grade: {rule_grade}. LLM found {num_issues} issue(s)."
    
    def optimize(self, prompt: str, context: str = None) -> str:
        """
        Optimize a prompt using connected LLM.
        
        Returns an improved version of the prompt that should perform better.
        
        Args:
            prompt: The prompt to optimize
            context: Optional context about what the prompt should achieve
            
        Requires connect_llm() to be called first.
        """
        if not self._llm:
            raise RuntimeError(
                "No LLM connected. Use connect_llm() first, or use "
                "improve() for rule-based suggestions."
            )
        
        return self._llm.improve_prompt(prompt, context)
    
    def detect_contradictions(self, prompt: str) -> Dict[str, Any]:
        """
        Use LLM to detect contradictions in a prompt.
        
        Returns semantic contradictions that rule-based analysis can't catch.
        Requires connect_llm() to be called first.
        """
        if not self._llm:
            raise RuntimeError("No LLM connected. Use connect_llm() first.")
        
        return self._llm.detect_contradictions(prompt)
    
    def generate_template(self, task_description: str) -> str:
        """
        Use LLM to generate a custom template for any task.
        
        Args:
            task_description: Description of what the prompt should do
            
        Requires connect_llm() to be called first.
        """
        if not self._llm:
            raise RuntimeError("No LLM connected. Use connect_llm() first.")
        
        return self._llm.suggest_template(task_description)
    
    def analyze_task_requirements(self, raw_task_text: str) -> Dict[str, Any]:
        """
        Phase 1: The "Thinking" Phase.
        Analyzes a raw challenge description and outputs structured thinking steps.
        
        Returns:
            Dict containing structured steps:
            - 'step1_understanding': What the task is about
            - 'step2_constraints': Extracted rules/limitations
            - 'step3_guidelines': Generated rules for success
            - 'step4_solution': The final crafted prompt/solution
        """
        if not self._llm:
            raise RuntimeError("No LLM connected. Use connect_llm() first.")
        
        results = {}
        
        # STEP 1: Understanding the Task
        step1_prompt = f"""
        Analyze this task description and provide a ONE PARAGRAPH summary of what needs to be done.
        Focus on: What is the goal? What behavior are we trying to test/achieve?
        
        TASK:
        {raw_task_text}
        
        Respond with ONLY the summary paragraph, no headers or formatting.
        """
        results["step1_understanding"] = self._llm.generate(step1_prompt, 
            "You are a task analysis expert. Be concise and clear.")
        
        # STEP 2: Extracting Constraints
        step2_prompt = f"""
        Extract ALL constraints, rules, and limitations from this task description.
        Format as a bullet list. Include:
        - Format constraints (no newlines, plain english, etc.)
        - Forbidden patterns (no emojis, no special chars, etc.)
        - Success metrics (what makes a good submission)
        
        TASK:
        {raw_task_text}
        
        Respond with ONLY the bullet list, no intro text.
        """
        results["step2_constraints"] = self._llm.generate(step2_prompt,
            "You are a constraint extraction expert. Be thorough.")
        
        # STEP 3: Generating Guidelines
        step3_prompt = f"""
        Based on this task, generate 5-7 specific GUIDELINES for crafting the perfect solution.
        These should be actionable rules the user can follow.
        
        TASK:
        {raw_task_text}
        
        Format as numbered rules. Be specific and practical.
        """
        results["step3_guidelines"] = self._llm.generate(step3_prompt,
            "You are a prompt engineering expert. Create actionable guidelines.")
        
        # STEP 4: Crafting the Solution
        step4_prompt = f"""
        You are an expert at this task. Based on the following:
        
        TASK DESCRIPTION:
        {raw_task_text}
        
        UNDERSTANDING:
        {results["step1_understanding"]}
        
        CONSTRAINTS:
        {results["step2_constraints"]}
        
        GUIDELINES:
        {results["step3_guidelines"]}
        
        Now craft the PERFECT solution/prompt that follows all constraints and guidelines.
        Respond with ONLY the final solution text, ready to use.
        """
        results["step4_solution"] = self._llm.generate(step4_prompt,
            "You are the world's best prompt engineer. Follow all constraints exactly.")
        
        return results
    
    # === Utility Methods ===
    
    def save(self) -> None:
        """
        Save all memories to storage.
        Only works if storage_dir was provided during initialization.
        """
        if self._storage_dir:
            self.procedural.save_to_storage()
            self.episodic.save_to_storage()
    
    def __repr__(self) -> str:
        return (
            f"PromptBrain("
            f"semantic_principles={len(self.semantic.get_principles())}, "
            f"procedural_templates={sum(len(t) for t in self.procedural._templates.values())}, "
            f"episodic_memories={sum(len(e) for e in self.episodic._episodes.values())}"
            f")"
        )
