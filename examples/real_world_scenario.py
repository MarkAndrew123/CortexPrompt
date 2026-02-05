"""
Real World Scenario: Secure Code Refactoring

This script demonstrates how a developer would use CortexPrompt to fix a security issue.
Scenario: You found vulnerable code and want to fix it, but your initial prompt is lazy.
"""

from cortex import PromptBrain
import time

def main():
    print("🚀 STARTING REAL-WORLD SCENARIO: Security Refactoring\n")
    
    # 1. Initialize the Brain
    # Auto-connects to Groq/Gemini for intelligence
    brain = PromptBrain(storage_dir="brain_data")
    
    # 2. Set Context (The Attention Mechanism)
    # We tell the brain we are in "Security Mode"
    brain.set_focus("security engineering review")
    print(f"🧠 Brain Focus: {brain.attention.current_context}")
    
    # 3. The "Lazy" User Prompt
    # Real users often write short, vague prompts first
    user_prompt = "fix this login function it has sql injection"
    print(f"\n👤 User Input: '{user_prompt}'")
    
    # 4. Immediate Evaluation (The Prefrontal Cortex)
    # The brain checks if this prompt is good enough
    print("\n🔍 Analyzing Prompt Quality...")
    evaluation = brain.evaluate(user_prompt)
    
    print(f"   Grade: {evaluation['grade']}")
    print(f"   Issues: {len(evaluation['critique'])} detected")
    # Show the first critique point
    if evaluation['critique']:
        print(f"   Critique: {evaluation['critique'][0]}")

    # 5. Intelligent Optimization (The Neocortex)
    # The brain rewrites the prompt to be professional and effective
    print("\n✨ Optimizing Prompt (consulting LLM)...")
    better_prompt = brain.optimize(user_prompt)
    
    print("-" * 50)
    print("✅ OPTIMIZED PROMPT:")
    print(better_prompt)
    print("-" * 50)
    
    # 6. Procedural Memory Retrieval
    # Did the brain find a relevant template for this task?
    print("\n📚 Checking Procedural Memory (Templates)...")
    # Logic: The optimization likely classified this as 'code_generation' or 'security'
    # Let's see if we have a template for 'code' that fits
    templates = brain.attention.get_relevant_memories(user_prompt)["procedural"]
    
    if templates:
        print(f"   Found {len(templates)} relevant templates.")
        top_template = templates[0]
        print(f"   Top Recommendation: '{top_template['name']}' matches context.")
    else:
        print("   No exact template match found yet (Brain will learn one soon!)")

    # 7. Learning (Episodic Memory)
    # Validating the result and teaching the brain
    print("\n🎓 Learning from this interaction...")
    brain.learn(
        prompt=better_prompt,
        outcome="success", 
        task_type="security_fix",
        score=0.95,
        notes="Optimized prompt produced secure parameterized queries"
    )
    print("   Episode stored! The brain is now smarter about security fixes.")

if __name__ == "__main__":
    main()
