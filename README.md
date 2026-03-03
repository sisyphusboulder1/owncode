# Custom AI Agent

A 100% free, locally-running AI agent similar to Claude Code, built from scratch using Python and Ollama.

## Features

- **Local Execution**: Uses Ollama with `llama3.1` (or your model of choice) to ensure privacy and zero cost.
- **Tool System**: Securely runs system commands and manipulates files.
- **Agent Loop**: Implements a Think -> Act -> Observe ReAct loop.
- **Interactive TUI**: Beautiful and interactive command-line interface using `prompt_toolkit` and `rich`.
- **Advanced Context**: Features a history manager that auto-truncates to prevent context overflow while preserving tool call chains.
- **Extensible**: Includes skeletons for Model Context Protocol (MCP) and Language Server Protocol (LSP) integrations.

## Setup

1. **Setup Python Environment**:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate.bat
   # On Mac/Linux:
   source venv/bin/activate
   
   pip install -r requirements.txt
   ```

2. **Configure your LLM**:

   **Option A: Local Ollama (100% Free & Private)**
   Download from [ollama.com](https://ollama.com) and pull a model:
   ```bash
   ollama run llama3.1
   ```

   **Option B: Cloud Providers (Groq, Gemini, OpenAI)**
   Create a `.env` file in the root directory based on `.env.example`:
   ```env
   GROQ_API_KEY="your_api_key_here"
   # Or GEMINI_API_KEY="..."
   # Or OPENAI_API_KEY="..."
   ```
   The agent will automatically detect the key and switch providers.

## Usage

Run the agent interactively:
```bash
python main.py
```
Type your commands in the prompt. You can ask it to:
- "List the files in this directory"
- "Create a new python script that calculates fibonacci"
- "Refactor xyz code"
