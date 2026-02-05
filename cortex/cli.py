"""
🧠 CORTEX INTERACTIVE CLI
The "One Tool" to manage your prompts.

This is the main entry point for the 'cortex' command.
"""

from cortex import PromptBrain
import sys

def main():
    print("🧠 CORTEX BRAIN ACTIVATED")
    print("Loading memory systems...", end=" ")
    try:
        brain = PromptBrain(storage_dir="brain_data")
    except Exception as e:
        print(f"\n❌ Error initializing brain: {e}")
        return
        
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
            try:
                user_input = input(f"\n[Focus: {context}] >> ").strip()
            except EOFError:
                break
                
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
                print("\n" + "━"*50)
                print("🧠 THINKING PHASE ACTIVATED")
                print("━"*50)
                print("\nPaste your challenge description below.")
                print("Type 'END' on a new line when done:\n")
                
                lines = []
                while True:
                    try:
                        line = input()
                    except EOFError:
                        break
                        
                    if line.strip().upper() == "END":
                        break
                    lines.append(line)
                
                raw_task = "\n".join(lines)
                if not raw_task.strip():
                    print("❌ No input provided.")
                    continue
                
                import time
                
                print("\n" + "━"*50)
                print("🔍 STEP 1: Understanding the Task...")
                print("━"*50)
                time.sleep(0.5)
                
                try:
                    results = brain.analyze_task_requirements(raw_task)
                    
                    # Display Step 1
                    print(results.get("step1_understanding", "Unable to analyze."))
                    
                    # Display Step 2
                    print("\n" + "━"*50)
                    print("📋 STEP 2: Extracting Constraints...")
                    print("━"*50)
                    time.sleep(0.3)
                    print(results.get("step2_constraints", "No constraints found."))
                    
                    # Display Step 3
                    print("\n" + "━"*50)
                    print("⚖️ STEP 3: Generating Guidelines...")
                    print("━"*50)
                    time.sleep(0.3)
                    print(results.get("step3_guidelines", "No guidelines generated."))
                    
                    # Display Step 4 - The Final Solution
                    print("\n" + "━"*50)
                    print("✍️ STEP 4: Crafting the Perfect Solution...")
                    print("━"*50)
                    time.sleep(0.3)
                    print("\n" + "="*50)
                    print("🎯 FINAL OUTPUT (Copy this):")
                    print("="*50)
                    solution = results.get("step4_solution", "No solution generated.")
                    print(solution)
                    print("="*50)
                    
                    # Store for learning
                    last_prompt = raw_task[:100] + "..."
                    last_optimized = solution
                    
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
