"""
Gemini Integration Example - CortexPrompt with LLM Power

This example shows how to use CortexPrompt with Google's Gemini
for deep semantic analysis of prompts.

Requirements:
    pip install google-generativeai
    
Usage:
    Set your API key and run:
    PYTHONPATH=. python examples/with_gemini.py
"""

import os
from cortex import PromptBrain


def main():
    # === GET YOUR API KEY ===
    # Option 1: Set environment variable
    # export GEMINI_API_KEY="your-key-here"
    #
    # Option 2: Replace this line with your key (don't commit!)
    api_key = os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY_HERE")
    
    if api_key == "YOUR_API_KEY_HERE":
        print("❌ Please set your GEMINI_API_KEY environment variable")
        print("   export GEMINI_API_KEY='your-key-here'")
        print("   Or edit this file and replace YOUR_API_KEY_HERE")
        return
    
    # Initialize brain and connect Gemini
    brain = PromptBrain()
    
    print("=" * 60)
    print("CORTEX PROMPT + GEMINI - LLM-Powered Analysis")
    print("=" * 60)
    
    # Connect to Gemini (uses gemini-1.5-flash by default - fast & free)
    brain.connect_llm(
        provider="gemini",
        api_key=api_key,
        model="gemini-1.5-flash"  # Fast, free tier friendly
    )
    
    # =========================================================
    # Example 1: Deep Evaluation (Rule-based + LLM)
    # =========================================================
    print("\n📊 Example 1: Deep Evaluation\n")
    
    test_prompt = "Write something good about AI"
    
    print(f"Prompt: '{test_prompt}'")
    print("-" * 40)
    
    result = brain.deep_evaluate(test_prompt)
    
    print(f"Combined Score: {result['combined_score']}")
    print(f"Summary: {result['summary']}")
    
    if 'llm_powered' in result and 'issues' in result['llm_powered']:
        print("\nLLM Detected Issues:")
        for issue in result['llm_powered']['issues'][:3]:
            print(f"  • {issue}")
    
    if 'llm_powered' in result and 'suggestions' in result['llm_powered']:
        print("\nLLM Suggestions:")
        for sugg in result['llm_powered']['suggestions'][:3]:
            print(f"  • {sugg}")
    
    # =========================================================
    # Example 2: Optimize a prompt
    # =========================================================
    print("\n" + "=" * 60)
    print("🚀 Example 2: Optimize Prompt\n")
    
    weak_prompt = "Summarize this article for me"
    
    print(f"Original: '{weak_prompt}'")
    print("-" * 40)
    
    optimized = brain.optimize(
        weak_prompt,
        context="I need a concise summary for a business report"
    )
    
    print("Optimized:")
    print(optimized)
    
    # =========================================================
    # Example 3: Detect Contradictions
    # =========================================================
    print("\n" + "=" * 60)
    print("⚠️ Example 3: Detect Contradictions\n")
    
    contradictory_prompt = """Write a brief, comprehensive analysis 
    that is both simple for beginners and technically detailed for experts.
    Keep it under 100 words but include all the important details."""
    
    print("Prompt with contradictions:")
    print(f"'{contradictory_prompt[:80]}...'")
    print("-" * 40)
    
    contradictions = brain.detect_contradictions(contradictory_prompt)
    
    print(f"Has contradictions: {contradictions.get('has_contradictions', False)}")
    print(f"Severity: {contradictions.get('severity', 'unknown')}")
    
    if contradictions.get('contradictions'):
        print("\nContradictions found:")
        for c in contradictions['contradictions']:
            print(f"  • {c}")
    
    # =========================================================
    # Example 4: Generate Custom Template
    # =========================================================
    print("\n" + "=" * 60)
    print("📝 Example 4: Generate Custom Template\n")
    
    task = "Create a prompt for reviewing Python code for security vulnerabilities"
    
    print(f"Task: '{task}'")
    print("-" * 40)
    
    template = brain.generate_template(task)
    
    print("Generated Template:")
    print(template[:500] + "..." if len(template) > 500 else template)
    
    print("\n" + "=" * 60)
    print("Demo complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
