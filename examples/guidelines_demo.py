"""
Guidelines Demo

Demonstrates how CortexPrompt provides guidelines for crafting perfect prompts
through its Semantic Memory (Rules) and Procedural Memory (Templates).
"""

from cortex import PromptBrain

def main():
    brain = PromptBrain()
    
    print("\n" + "="*50)
    print("1. RETRIEVING GENERAL GUIDELINES (Semantic Memory)")
    print("="*50)
    # The brain stores knowledge about what makes a prompt good
    rules = brain.semantic.get_all_rules()
    for category, rule_list in rules.items():
        print(f"\n[{category.upper()}]")
        for rule in rule_list[:2]: # Show first 2 of each
            print(f"  • {rule}")
            
    print("\n" + "="*50)
    print("2. RETRIEVING PERFECT TEMPLATES (Procedural Memory)")
    print("="*50)
    # The brain stores "perfect" templates for common tasks
    print("Example: Asking for a 'Chain of Thought' template:")
    template = brain.procedural.get_template("reasoning")
    if template:
        print(f"\nTemplate: {template.name}")
        print("-" * 30)
        print(template.template)
        print("-" * 30)
        print(f"Brain Insight: {template.brain_insight}")

    print("\n" + "="*50)
    print("3. GETTING CRITIQUE ON A BAD PROMPT")
    print("="*50)
    # The brain applies these guidelines to critique you
    bad_prompt = "write code"
    print(f"Input: '{bad_prompt}'\n")
    
    analysis = brain.evaluate(bad_prompt)
    print(f"Grade: {analysis.get('grade')}")
    print("Critique based on guidelines:")
    for suggestion in analysis.get('top_suggestions', []):
        print(f"  ❌ {suggestion}")

if __name__ == "__main__":
    main()
