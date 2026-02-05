"""
Unified Analyzer - Orchestrating All Brain Regions

Like the brain's global workspace that integrates information from
specialized regions, this module combines all evaluators into a
coherent assessment.

The brain doesn't process information in isolation - regions constantly
communicate and integrate. This analyzer does the same.
"""

from typing import Dict, Any, Optional
from .prefrontal import PrefrontalEvaluator
from .sensory import SensoryAnalyzer
from .limbic import LimbicAssessor


class UnifiedAnalyzer:
    """
    The brain's global workspace for prompt analysis.
    
    Integrates analysis from:
    - Prefrontal: Planning, inhibition, structure
    - Sensory: Clarity, ambiguity, coherence
    - Limbic: Risk, tone, reward potential
    
    Brain Analogy:
    - Global Workspace Theory: Consciousness emerges from integration
    - Neural binding: Separate features combine into unified perception
    - Executive attention: Prioritizes what matters most
    """
    
    def __init__(self):
        self.prefrontal = PrefrontalEvaluator()
        self.sensory = SensoryAnalyzer()
        self.limbic = LimbicAssessor()
    
    def analyze(self, prompt: str, stated_goal: str = None) -> Dict[str, Any]:
        """
        Complete brain-inspired analysis of a prompt.
        
        Args:
            prompt: The prompt to analyze
            stated_goal: Optional description of what the prompt should achieve
            
        Returns:
            Comprehensive analysis from all brain regions
        """
        # Gather analysis from each region
        prefrontal_result = self.prefrontal.evaluate(prompt, stated_goal)
        sensory_result = self.sensory.evaluate(prompt)
        limbic_result = self.limbic.evaluate(prompt)
        
        # Calculate integrated score
        weights = {
            "prefrontal": 0.35,  # Structure and planning most important
            "sensory": 0.35,    # Clarity equally important
            "limbic": 0.30,     # Risk assessment slightly less weight
        }
        
        integrated_score = (
            prefrontal_result["prefrontal_score"] * weights["prefrontal"] +
            sensory_result["sensory_score"] * weights["sensory"] +
            limbic_result["limbic_score"] * weights["limbic"]
        )
        
        # Compile top suggestions
        top_suggestions = self._compile_suggestions(
            prefrontal_result, sensory_result, limbic_result
        )
        
        # Generate overall assessment
        grade = self._calculate_grade(integrated_score)
        
        return {
            # Individual region reports
            "prefrontal": prefrontal_result,
            "sensory": sensory_result,
            "limbic": limbic_result,
            
            # Integrated metrics
            "integrated_score": round(integrated_score, 2),
            "grade": grade,
            "top_suggestions": top_suggestions,
            
            # Quick summary
            "summary": self._generate_summary(
                integrated_score, 
                prefrontal_result, 
                sensory_result, 
                limbic_result
            ),
            
            # Brain insights
            "brain_insights": self._collect_insights(
                prefrontal_result, sensory_result, limbic_result
            )
        }
    
    def quick_check(self, prompt: str) -> Dict[str, Any]:
        """
        Fast evaluation for common issues only.
        Like rapid automatic processing vs. slow deliberate analysis.
        """
        # Just check the most critical issues
        inhibitions = self.prefrontal.check_inhibition(prompt)
        risks = self.limbic.assess_risk(prompt)
        ambiguities = self.sensory.detect_ambiguity(prompt)
        
        critical_issues = []
        
        for i in inhibitions:
            if i.severity in ["high", "critical"]:
                critical_issues.append(f"[{i.severity.upper()}] {i.reason}")
        
        for r in risks:
            if r.severity in ["high", "critical"]:
                critical_issues.append(f"[{r.severity.upper()}] {r.description}")
        
        if len(ambiguities) > 5:
            critical_issues.append(f"[MEDIUM] {len(ambiguities)} ambiguous terms detected")
        
        return {
            "pass": len(critical_issues) == 0,
            "critical_issues": critical_issues,
            "issue_count": len(critical_issues),
            "recommendation": "Proceed" if not critical_issues else "Review issues before proceeding"
        }
    
    def _compile_suggestions(
        self, 
        prefrontal: Dict, 
        sensory: Dict, 
        limbic: Dict
    ) -> list:
        """Compile and prioritize suggestions from all regions."""
        suggestions = []
        
        # From prefrontal - structure and inhibition
        for inhibition in prefrontal.get("inhibitions", []):
            if inhibition["severity"] in ["high", "critical"]:
                suggestions.append({
                    "priority": "high",
                    "source": "prefrontal",
                    "issue": inhibition["reason"],
                    "fix": inhibition["suggestion"]
                })
        
        # Missing structural elements
        structure = prefrontal.get("structure", {})
        for element, info in structure.items():
            if element != "overall_structure_score" and isinstance(info, dict):
                if not info.get("present") and info.get("importance", 0) > 0.7:
                    suggestions.append({
                        "priority": "medium",
                        "source": "prefrontal",
                        "issue": f"Missing: {info['description']}",
                        "fix": f"Add {element.replace('_', ' ')}"
                    })
        
        # From sensory - clarity issues
        for issue in sensory.get("top_issues", []):
            suggestions.append({
                "priority": "medium",
                "source": "sensory",
                "issue": issue,
                "fix": "Simplify or clarify the flagged element"
            })
        
        # From limbic - risks
        for risk in limbic.get("risks", []):
            if risk["severity"] in ["high", "critical"]:
                suggestions.append({
                    "priority": "high",
                    "source": "limbic",
                    "issue": risk["description"],
                    "fix": risk["mitigation"]
                })
        
        # From limbic - conflicts
        for conflict in limbic.get("conflict_check", {}).get("conflicts", []):
            suggestions.append({
                "priority": "high",
                "source": "limbic",
                "issue": conflict,
                "fix": "Resolve the contradiction by choosing one direction"
            })
        
        # Sort by priority and limit
        priority_order = {"high": 0, "medium": 1, "low": 2}
        suggestions.sort(key=lambda x: priority_order.get(x["priority"], 2))
        
        return suggestions[:7]  # Top 7 suggestions
    
    def _calculate_grade(self, score: float) -> str:
        """Convert numeric score to letter grade."""
        if score >= 0.9:
            return "A"
        elif score >= 0.8:
            return "B+"
        elif score >= 0.7:
            return "B"
        elif score >= 0.6:
            return "C+"
        elif score >= 0.5:
            return "C"
        elif score >= 0.4:
            return "D"
        else:
            return "F"
    
    def _generate_summary(
        self, 
        score: float,
        prefrontal: Dict,
        sensory: Dict,
        limbic: Dict
    ) -> str:
        """Generate a concise summary of the analysis."""
        # Determine the weakest area
        scores = {
            "structure/planning": prefrontal["prefrontal_score"],
            "clarity": sensory["sensory_score"],
            "risk/potential": limbic["limbic_score"]
        }
        
        weakest = min(scores, key=scores.get)
        strongest = max(scores, key=scores.get)
        
        if score >= 0.8:
            summary = f"Excellent prompt. Strongest in {strongest}."
        elif score >= 0.6:
            summary = f"Good prompt with room for improvement in {weakest}."
        elif score >= 0.4:
            summary = f"Needs work. Focus on improving {weakest}."
        else:
            summary = f"Significant issues detected. Priority: address {weakest}."
        
        return summary
    
    def _collect_insights(
        self,
        prefrontal: Dict,
        sensory: Dict,
        limbic: Dict
    ) -> list:
        """Collect brain-inspired insights from all regions."""
        insights = []
        
        # Cognitive load insight
        cog_load = prefrontal.get("cognitive_load", {})
        if cog_load.get("is_overloaded"):
            insights.append(cog_load.get("brain_insight", ""))
        
        # Clarity insight
        clarity = sensory.get("clarity", {})
        if clarity.get("brain_insight"):
            insights.append(clarity["brain_insight"])
        
        # Limbic insight
        tone = limbic.get("tone", {})
        if tone.get("brain_insight"):
            insights.append(tone["brain_insight"])
        
        return insights[:3]  # Top 3 insights
