"""
Attention Mechanism Demo

Shows how the brain focuses on relevant memories.
"""

from cortex import PromptBrain

def main():
    # Initialize brain with storage to keep memories
    # Disable LLM for this demo to focus purely on attention mechanism speed
    brain = PromptBrain(storage_dir="brain_data", auto_connect_llm=False)
    
    print("🧠 Teaching the brain some patterns...")
    
    # 1. Teach it about Security
    brain.learn(
        prompt="Review this code for sql injection",
        outcome="success",
        context="security"
    )
    brain.learn(
        prompt="Find vulnerabilities in this function",
        outcome="success",
        context="security"
    )
    
    # 2. Teach it about Creative Writing
    brain.learn(
        prompt="Write a poem about rust",
        outcome="success",
        context="creative"
    )
    
    # 3. Create a Security Template
    brain.procedural.add_template(
        name="Security Audit",
        template="Act as a security expert. Review the following code...",
        description="Standard security review template",
        tags=["security", "audit", "code"]
    )
    
    print("\n" + "="*50)
    print("TEST 1: No Focus")
    print("="*50)
    
    prompt = "Check this login function"
    result = brain.evaluate(prompt)
    
    print(f"Prompt: '{prompt}'")
    if "relevant_past_experience" in result:
        print(f"Found {len(result['relevant_past_experience'])} relevant memories")
    else:
        print("No specific focus memories found (default mode)")
        
    print("\n" + "="*50)
    print("TEST 2: Set Focus to 'Security'")
    print("="*50)
    
    brain.set_focus("security audit")
    result = brain.evaluate(prompt)
    
    print(f"Focus: 'security audit'")
    print(f"Prompt: '{prompt}'")
    
    if "relevant_past_experience" in result:
        print(f"\n✅ Found {len(result['relevant_past_experience'])} relevant past experiences!")
        for mem in result['relevant_past_experience']:
            print(f"   - Recall: '{mem['item']['prompt']}' (Score: {mem['relevance_score']:.2f})")
            
    if "relevant_templates" in result:
        print(f"\n✅ Found {len(result['relevant_templates'])} relevant templates!")
        for temp in result['relevant_templates']:
            print(f"   - Template: {temp['item']['name']} (Score: {temp['relevance_score']:.2f})")

if __name__ == "__main__":
    main()
