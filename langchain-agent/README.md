# LangChain Agent

A Python package demonstrating how to build an Claude Code-like AI coding agent using LangChain.

## Overview

This project integrates:
- **LangChain**: Framework for building LLM applications
- **Anthropic Claude**: AI model for reasoning and task execution
- **File Management Tools**: Automated file operations through an AI agent

## Quick Start

### Installation

```bash
uv sync
```

### Usage

```python
from agent import run_modify_task

result = run_modify_task(
    task="Add a short README.md that explains this repository.",
    repo_path="."
)
print(result)
```

Or run directly:
```bash
uv run python agent.py "Add a short README.md that explains this repository."
```

## Features

- Intelligent file agent powered by Claude AI
- Safe file operations restricted to a specified directory
- Structured JSON responses with changed files and summaries
- Configurable model and temperature settings

## Project Structure

- `agent.py`: Main agent implementation
- `pyproject.toml`: Project configuration
- `uv.lock`: Locked dependencies

## Dependencies

- langchain
- langchain-community
- langchain-anthropic

## License

MIT License
