# 🤖 Local AI Agent with LangChain + Ollama

This is a simple **Python AI agent** that runs locally using **Ollama** and **LangChain**.

No API keys.
No cloud bills.
Just a real agent that can think, use tools, and get work done.

I built this to actually understand how agents work — not just talk about them.

---

## ✨ What this agent can do

- 🔍 Search the web (DuckDuckGo)
- 📝 Write content to files
- 🧮 Do math calculations
- 💬 Chat in an interactive CLI
- 🧠 Decide when to use tools on its own

All running **locally**.

---

## 🧠 How it works (simple version)

- Ollama provides the LLM (the brain)
- LangChain handles tool calling
- The agent decides:
  - When to search
  - When to write files
  - When to calculate
  - When to just answer

This is a real agent loop, not just prompt + response.

---

## 📦 Requirements

- Python 3.9+
- Ollama installed and running
- Any Ollama-supported model (example below)

---

## ⚙️ Installation

Clone the repo and install dependencies:

```bash
pip install -r requirements.txt
Make sure Ollama is running:

ollama serve


Pull a model if needed:

ollama pull gpt-oss:120b-cloud


(You can switch to smaller models for speed.)

▶️ Run the agent
python my_first_agent.py


Type quit to exit.

🗣 Example prompts
Find the latest posts from learn_with_san on X and summarize them
Write a file called notes.txt with 5 lessons about AI agents
Calculate (25 * 4) + 10
Explain how this agent works in simple words

⚠️ Important notes

Web search uses DuckDuckGo (not X API)

X / Twitter results may be slow or inconsistent

The math tool uses eval() (demo only, not production-safe)

No memory yet — each request is stateless


🤝 Contributing

This is a learning-in-public project.

Ideas, issues, and improvements are welcome.
Open a PR or start a discussion.