# 🧠 CortexPrompt
> *A brain-inspired prompt engineering toolkit for Python.*

CortexPrompt applies neuroscience principles to help you **craft, evaluate, and optimize** prompts for LLMs. It remembers what works, warns you about risks, and learns from every interaction.

## 🚀 Key Features

| Feature | Brain Analogy | What it does |
|---------|---------------|--------------|
| **Memory** | Hippocampus | Remembers past prompts & outcomes to stop you from repeating mistakes. |
| **Templates** | Procedural Memory | Stores reusable "skills" (templates) that get better with practice. |
| **Attention** | Sensory Gating | Filters vast context to focus only on what's relevant to the current task. |
| **Evaluation** | Prefrontal Cortex | Analyzes prompts for clarity, risk, and structure before you send them. |
| **LLM Integration** | Neocortex | (Optional) Connects to Gemini/Groq/OpenAI to rewrite and optimize prompts. |

## 📦 Installation

```bash
pip install cortex-prompt
```

## ⚡ Quick Start

### 1. Interactive CLI (The "One Tool")
The easiest way to use CortexPrompt is the interactive dashboard. You can evaluate, optimize, and learn from one place.

```bash
python examples/interactive_cli.py
```

Commands:
- Type any prompt to **Evaluate** it
- `/optimize [prompt]` to rewrite it
- `/focus [topic]` to change context (e.g. `/focus security`)
- `/learn` to save the experience

### 2. Programmatic Usage
```python
from cortex import PromptBrain

brain = PromptBrain()
# ...
```

### 2. Intelligent Optimization (With Free LLM)
The package auto-connects to Groq (Llama 3.3) if you have an API key, or falls back to Gemini.

```python
# Auto-improves your prompt
better_prompt = brain.optimize("Write code for me")

print(better_prompt)
# -> "Write a Python function to calculate Fibonacci numbers with error handling..."
```

### 3. Context-Aware Focus
```python
# Tell the brain what you are doing
brain.set_focus("security audit")

# Now it checks against security best practices and past security failures
report = brain.evaluate("DROP TABLE users")
# -> RISKS DETECTED: Critical SQL Injection risk
```

## 🧠 The Architecture

- **`cortex.memory`**: 
    - `Episodic`: "I tried this prompt last week and it failed."
    - `Procedural`: "Here is the standard template for expert persona."
    - `Semantic`: "General rules about brevity and clarity."
- **`cortex.evaluation`**:
    - `Limbic`: "This prompt feels aggressive/risky."
    - `Prefrontal`: "Does this achieve the stated goal?"
- **`cortex.attention`**:
    - `FocusManager`: "Ignore creative writing templates, we are doing coding now."

## 🔧 Configuration
Set your API keys in your environment variables:
- `GROQ_API_KEY`: For fast Llama 3 models (Recommended/Free)
- `GEMINI_API_KEY`: For Google Gemini models
- `OPENAI_API_KEY`: For GPT-4o
