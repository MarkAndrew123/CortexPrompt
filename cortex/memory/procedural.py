"""
Procedural Memory - "How I Do It"

Inspired by the brain's procedural memory system in the basal ganglia and cerebellum.
Stores learned skills and patterns - templates that can be applied automatically.

Like how you can ride a bike without consciously thinking about balance,
this module stores prompt patterns that become second nature through use.
"""

from typing import Dict, List, Optional, Union
from dataclasses import dataclass, field
from datetime import datetime
import json
import os


@dataclass
class PromptTemplate:
    """A reusable prompt pattern/template."""
    task_type: str
    name: str
    template: str
    description: str
    variables: List[str]
    brain_insight: str  # Why this pattern works, brain-science style
    tags: List[str] = field(default_factory=list)
    success_rate: float = 0.0
    usage_count: int = 0
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

# ... (omitted lines) ...

    def add_template(
        self, 
        template: str, 
        name: str, 
        task_type: str = "general",
        description: str = "",
        tags: List[str] = None,
        variables: List[str] = None,
        brain_insight: str = "Learned pattern"
    ) -> None:
        """
        Add a template to procedural memory.
        Like motor learning - new patterns get encoded through practice.
        """
        new_template = PromptTemplate(
            task_type=task_type,
            name=name,
            template=template,
            description=description,
            tags=tags or [],
            variables=variables or [],
            brain_insight=brain_insight
        )
        
        task_type = task_type.lower()
        if task_type not in self._templates:
            self._templates[task_type] = []
        
        # Check for duplicates by name
        existing_names = [t.name for t in self._templates[task_type]]
        if new_template.name not in existing_names:
            self._templates[task_type].append(new_template)
            self._save()


class ProceduralMemory:
    """
    The brain's skill library for prompt engineering.
    
    Like procedural memory in humans, these are patterns that have been
    "compiled" through practice into automatic routines.
    
    Brain Analogy:
    - Basal ganglia automates learned sequences
    - Cerebellum refines motor patterns through practice
    - Once learned, procedures execute without conscious effort
    """
    
    def __init__(self, storage_path: Optional[str] = None):
        self._templates: Dict[str, List[PromptTemplate]] = {}
        self._storage_path = storage_path
        self._build_default_templates()
        
        if storage_path and os.path.exists(storage_path):
            self._load_from_storage()
    
    def _build_default_templates(self) -> None:
        """
        Default templates - like innate motor programs.
        These are "pre-wired" patterns that work across many situations.
        """
        defaults = [
            # === ROLE-BASED TEMPLATES ===
            PromptTemplate(
                task_type="general",
                name="Expert Role",
                template="""You are an expert {domain} specialist with {years} years of experience.

Your task: {task}

Requirements:
{requirements}

Format your response as: {format}""",
                description="Establishes authority and context through role-playing",
                variables=["domain", "years", "task", "requirements", "format"],
                brain_insight="Role assignment activates schema-based processing, similar to how adopting a mindset changes neural activation patterns"
            ),
            
            # === CHAIN-OF-THOUGHT TEMPLATES ===
            PromptTemplate(
                task_type="reasoning",
                name="Step-by-Step Reasoning",
                template="""Analyze the following problem step by step.

Problem: {problem}

Think through this systematically:
1. First, identify the key elements
2. Then, analyze relationships between elements
3. Consider potential approaches
4. Evaluate each approach
5. Select and justify your solution

Show your reasoning at each step before giving your final answer.""",
                description="Forces explicit reasoning chain for complex problems",
                variables=["problem"],
                brain_insight="Mirrors the prefrontal cortex's executive function - breaking complex tasks into sequential sub-goals"
            ),
            
            # === SUMMARIZATION TEMPLATES ===
            PromptTemplate(
                task_type="summarization",
                name="Structured Summary",
                template="""Summarize the following {content_type} for a {audience}.

Content:
{content}

Requirements:
- Length: {length}
- Focus on: {focus_areas}
- Tone: {tone}

Structure your summary as:
1. Key takeaway (1 sentence)
2. Main points ({num_points} bullet points)
3. Notable details (if space permits)""",
                description="Produces well-structured summaries with clear hierarchy",
                variables=["content_type", "audience", "content", "length", "focus_areas", "tone", "num_points"],
                brain_insight="Mimics how the brain compresses information - extracting gist first, then supporting details"
            ),
            
            # === CODE GENERATION TEMPLATES ===
            PromptTemplate(
                task_type="code_generation",
                name="Specification-First Code",
                template="""Write {language} code that accomplishes the following:

## Specification
{specification}

## Requirements
- Style: {style_guide}
- Error handling: {error_handling}
- Performance considerations: {performance}

## Interface
Input: {input_description}
Output: {output_description}

## Examples
{examples}

Provide the complete implementation with comments explaining key decisions.""",
                description="Produces well-specified, documented code",
                variables=["language", "specification", "style_guide", "error_handling", "performance", "input_description", "output_description", "examples"],
                brain_insight="Like the motor cortex, precise output requires precise input specification - garbage in, garbage out"
            ),
            
            # === ANALYSIS TEMPLATES ===
            PromptTemplate(
                task_type="analysis",
                name="Multi-Dimensional Analysis",
                template="""Analyze {subject} across the following dimensions:

{dimensions}

For each dimension:
1. Current state assessment
2. Key observations
3. Implications

Conclude with:
- Overall synthesis
- Recommendations (if applicable)
- Confidence level in your analysis

Subject details:
{details}""",
                description="Systematic multi-faceted analysis",
                variables=["subject", "dimensions", "details"],
                brain_insight="Mirrors distributed processing - different brain regions analyze different aspects, then integrate"
            ),
            
            # === FEW-SHOT TEMPLATES ===
            PromptTemplate(
                task_type="few_shot",
                name="Example-Guided Generation",
                template="""Learn from these examples and apply the same pattern:

Example 1:
Input: {example1_input}
Output: {example1_output}

Example 2:
Input: {example2_input}
Output: {example2_output}

Example 3:
Input: {example3_input}
Output: {example3_output}

Now apply this pattern:
Input: {actual_input}
Output:""",
                description="Pattern learning through examples",
                variables=["example1_input", "example1_output", "example2_input", "example2_output", "example3_input", "example3_output", "actual_input"],
                brain_insight="Activates the brain's pattern recognition - mirror neurons and hippocampal pattern completion"
            ),
            
            # === CONSTRAINT-BASED TEMPLATES ===
            PromptTemplate(
                task_type="constrained",
                name="Bounded Generation",
                template="""Generate {output_type} with the following constraints:

MUST include:
{must_include}

MUST NOT include:
{must_not_include}

Boundaries:
- Length: {length_bounds}
- Tone: {tone}
- Complexity level: {complexity}

Topic/Focus: {topic}""",
                description="Generation within explicit boundaries",
                variables=["output_type", "must_include", "must_not_include", "length_bounds", "tone", "complexity", "topic"],
                brain_insight="Inhibitory control - the prefrontal cortex sets boundaries that other regions must respect"
            ),
        ]
        
        for template in defaults:
            self.add_template(template)
    
    def add_template(
        self, 
        template: Union[str, PromptTemplate], 
        name: str = None, 
        task_type: str = "general",
        description: str = "",
        tags: List[str] = None,
        variables: List[str] = None,
        brain_insight: str = "Learned pattern"
    ) -> None:
        """
        Add a template to procedural memory.
        Like motor learning - new patterns get encoded through practice.
        """
        if isinstance(template, PromptTemplate):
            new_template = template
        else:
            new_template = PromptTemplate(
                task_type=task_type,
                name=name,
                template=template,
                description=description,
                tags=tags or [],
                variables=variables or [],
                brain_insight=brain_insight
            )
        
        target_type = new_template.task_type.lower()
        if target_type not in self._templates:
            self._templates[target_type] = []
        
        # Check for duplicates by name
        existing_names = [t.name for t in self._templates[target_type]]
        if new_template.name not in existing_names:
            self._templates[target_type].append(new_template)
            self.save_to_storage()
    
    def get_template(self, task_type: str, name: Optional[str] = None) -> Optional[PromptTemplate]:
        """
        Retrieve a template, optionally by name.
        Returns the highest success-rate template if no name specified.
        """
        templates = self._templates.get(task_type.lower(), [])
        
        if not templates:
            # Fall back to 'general' templates
            templates = self._templates.get("general", [])
        
        if not templates:
            return None
        
        if name:
            for t in templates:
                if t.name.lower() == name.lower():
                    return t
            return None
        
        # Return best performing template
        return max(templates, key=lambda t: (t.success_rate, t.usage_count))
    
    def get_templates_for_task(self, task_type: str) -> List[PromptTemplate]:
        """Get all templates for a task type."""
        return self._templates.get(task_type.lower(), [])

    def get_all_templates(self) -> Dict[str, PromptTemplate]:
        """
        Get all templates across all task types.
        Returns flattened dict of {name: template}.
        """
        all_templates = {}
        for templates in self._templates.values():
            for t in templates:
                all_templates[t.name] = t
        return all_templates
    
    def record_usage(self, template: PromptTemplate, success: bool) -> None:
        """
        Update template statistics based on usage outcome.
        Like motor learning - successful executions strengthen the pattern.
        """
        template.usage_count += 1
        # Exponential moving average for success rate
        alpha = 0.1  # Learning rate
        template.success_rate = (1 - alpha) * template.success_rate + alpha * (1.0 if success else 0.0)
    
    def fill_template(self, template: PromptTemplate, **kwargs) -> str:
        """
        Fill in a template with provided values.
        Returns the completed prompt.
        """
        result = template.template
        for var in template.variables:
            placeholder = "{" + var + "}"
            value = kwargs.get(var, f"[{var.upper()}]")
            result = result.replace(placeholder, str(value))
        return result
    
    def save_to_storage(self) -> None:
        """Persist templates to storage."""
        if not self._storage_path:
            return
        
        data = {}
        for task_type, templates in self._templates.items():
            data[task_type] = [
                {
                    "task_type": t.task_type,
                    "name": t.name,
                    "template": t.template,
                    "description": t.description,
                    "variables": t.variables,
                    "brain_insight": t.brain_insight,
                    "success_rate": t.success_rate,
                    "usage_count": t.usage_count,
                    "created_at": t.created_at,
                }
                for t in templates
            ]
        
        os.makedirs(os.path.dirname(self._storage_path), exist_ok=True)
        with open(self._storage_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def _load_from_storage(self) -> None:
        """Load templates from storage."""
        try:
            with open(self._storage_path, 'r') as f:
                data = json.load(f)
            
            for task_type, templates in data.items():
                for t in templates:
                    template = PromptTemplate(**t)
                    self.add_template(template)
        except (json.JSONDecodeError, FileNotFoundError):
            pass  # Use defaults if loading fails
