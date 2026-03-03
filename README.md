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

1. **Install Ollama**: Download from [ollama.com](https://ollama.com) and pull a model:
   ```bash
   ollama run llama3.1
   ```
2. **Setup Python Environment**:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\Activate.ps1
   # On Mac/Linux:
   source venv/bin/activate
   
   pip install -r requirements.txt
   ```

## Usage

Run the agent interactively:
```bash
python main.py
```
Type your commands in the prompt. You can ask it to:
- "List the files in this directory"
- "Create a new python script that calculates fibonacci"
- "Refactor xyz code"
