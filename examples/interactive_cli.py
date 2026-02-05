"""
🧠 CORTEX INTERACTIVE CLI
The "One Tool" to manage your prompts.

Usage:
  Run this script to enter an interactive session with the Brain.
  You can Evaluate, Optimize, Review Memory, and Change Focus all from here.
  
  Commands:
  - Just type a prompt to analyze it.
  - /focus [topic]   : Set the attention focus (e.g. /focus security)
  - /optimize [text] : rewritten the prompt using LLM
  - /learn           : Record the last result as a learning opportunity
  - /help            : Show commands
  - /exit            : Quit
"""


import sys
import os

# Add project root to path if running from examples dir
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

try:
    from cortex import PromptBrain
except ImportError:
    # Fail gracefully if path setup didn't work
    print("❌ Error: Could not import 'cortex'.")
    print("   Try running: pip install -e .")
    sys.exit(1)

def main():
    print("🧠 CORTEX BRAIN ACTIVATED")
    print("Loading memory systems...", end=" ")
    brain = PromptBrain(storage_dir="brain_data")
    print("Done!")
    
    print("-" * 50)
    print("Interactive Session Started. Type '/help' for commands.")
    print("-" * 50)

    last_prompt = None
    last_optimized = None

    while True:
        try:
            # Show current state in prompt
            context = brain.attention.current_context or "General"
            user_input = input(f"\n[Focus: {context}] >> ").strip()
            
            if not user_input:
                continue

            # === COMMAND HANDLING ===
            
            if user_input.lower() == "/exit":
                print("Saving memories... Goodbye! 👋")
                break
                
            elif user_input.lower() == "/help":
                print("\nCOMMANDS:")
                print("  (text)           : Analyze this prompt immediately")
                print("  /focus [topic]   : Set context (e.g. '/focus security')")
                print("  /clear           : Clear focus")
                print("  /optimize [text] : Rewrite using AI")
                print("  /solve           : Paste a challenge (Analysis -> Guidelines -> Prompt)")
                print("  /learn           : Save the last interaction to memory")
                print("  /stats           : Show brain stats")
                
            elif user_input.lower().startswith("/focus "):
                topic = user_input[7:].strip()
                brain.set_focus(topic)
            
            elif user_input.lower() == "/solve":
                print("\n🧠 THOUGHT PROCESS MODE ACTIVATED")
                print("Paste your challenge description below (Input 'END' on a new line when done):")
                
                lines = []
                while True:
                    line = input()
                    if line.strip().upper() == "END":
                        break
                    lines.append(line)
                
                raw_task = "\n".join(lines)
                if not raw_task.strip():
                    print("❌ No input provided.")
                    continue
                    
                print("\n🤔 Thinking... (Analyzing task requirements)")
                try:
                    analysis_result = brain.analyze_task_requirements(raw_task)
                    print("\n" + "="*50)
                    print("🧠 THINKING PHASE RESULTS")
                    print("="*50)
                    print(analysis_result["result_text"])
                    print("="*50)
                    
                    # Store as context for learning
                    last_prompt = raw_task[:100] + "..."
                    last_optimized = analysis_result["result_text"]
                    
                except Exception as e:
                    print(f"❌ Error during analysis: {e}")
                
            elif user_input.lower() == "/clear":
                brain.attention.clear_context()
                print("Focus cleared.")

            elif user_input.lower() == "/stats":
                print(f"\n🧠 BRAIN STATS:")
                print(f"  Procedural Templates: {len(brain.procedural.get_all_templates())}")
                print(f"  Episodic Memories:    {len(brain.episodic.get_recent_episodes(1000))}")
                
            elif user_input.lower().startswith("/optimize"):
                # If arg provided, optimize that. Else optimize last prompt.
                target = user_input[9:].strip()
                if not target and last_prompt:
                    target = last_prompt
                elif not target:
                    print("❌ No prompt to optimize. Type '/optimize [prompt]'.")
                    continue
                    
                print(f"\n✨ Optimizing: '{target}'...")
                improved = brain.optimize(target)
                print(f"\n✅ RESULT:\n{improved}")
                last_optimized = improved
                last_prompt = target # Update context

            elif user_input.lower() == "/learn":
                if not last_prompt:
                    print("❌ Nothing to learn yet. Evaluate or Optimize something first.")
                    continue
                
                print("\n🎓 Recording Experience...")
                outcome = input("  Outcome (success/failure)? > ").strip().lower()
                notes = input("  Notes? > ").strip()
                
                brain.learn(
                    prompt=last_optimized or last_prompt,
                    outcome=outcome,
                    task_type="interactive",
                    notes=notes,
                    context=brain.attention.current_context
                )
                print("  Saved to Episodic Memory.")

            else:
                # Default: Evaluate the prompt
                print(f"\n🔍 Analyzing...")
                last_prompt = user_input
                report = brain.evaluate(user_input)
                
                print(f"  Grade: {report.get('grade', 'N/A')}")
                if report.get('critique'):
                    print("  Critique:")
                    for c in report.get('critique'):
                        print(f"   - {c}")
                
                # Check for relevant memories
                memories = brain.attention.get_relevant_memories(user_input)
                if memories['procedural']:
                    print(f"\n  📚 Found {len(memories['procedural'])} relevant templates.")
                    print(f"     Tip: Try formatting like '{memories['procedural'][0]['name']}'")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"\n❌ Loop Error: {e}")

if __name__ == "__main__":
    main()
