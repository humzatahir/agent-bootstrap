# Demo Package: AI-Powered File Management Agent

A Python package that demonstrates how to build an AI agent using LangChain and Anthropic's Claude API to perform file operations (read, write, and list files) within a specified repository.

## Overview

This project showcases the integration of:
- **LangChain**: A framework for building applications with language models
- **Anthropic Claude**: A powerful AI model for reasoning and task execution
- **File Management Tools**: Automated file operations through an AI agent

## Features

- **Intelligent File Agent**: Uses Claude AI to understand and execute file management tasks
- **Safe Operations**: All file operations are restricted to a specified root directory
- **JSON Response Format**: Structured output with changed files and operation summaries
- **Flexible Configuration**: Support for custom models and temperature settings

## Installation

This project uses Python 3.12 and manages dependencies with `uv`.

```bash
# Install dependencies
uv sync
```

## Dependencies

- `langchain`: LLM framework
- `langchain-community`: Community integrations for LangChain
- `langchain-anthropic`: Anthropic Claude integration

## Usage

### Basic Example

```python
from agent import run_modify_task

# Execute a file management task
result = run_modify_task(
    task="Add a short README.md that explains this repository.",
    repo_path="."
)

print(result)
# Output: {"changed_files": [...], "summary": "..."}
```

### Running the Main Script

```bash
python agent.py
```

This will execute the default task of creating a README.md file.

## Project Structure

- `agent.py`: Main module containing the agent builder and task runner
- `pyproject.toml`: Project configuration and dependencies
- `uv.lock`: Locked dependency versions

## How It Works

1. **Agent Creation**: `build_modify_agent()` creates an AI agent with file management tools
2. **Task Execution**: `run_modify_task()` sends a task to the agent and receives structured JSON responses
3. **File Operations**: The agent uses LangChain's FileManagementToolkit to safely perform operations

## API Reference

### `build_modify_agent(repo_path, model=None)`

Creates and returns a file management agent.

**Parameters:**
- `repo_path` (str): Root directory for file operations
- `model` (ChatAnthropic, optional): Custom Claude model instance

**Returns:** An agent instance ready to process tasks

### `run_modify_task(task, repo_path, model=None)`

Executes a file management task and returns structured results.

**Parameters:**
- `task` (str): Description of the task to perform
- `repo_path` (str): Root directory for file operations
- `model` (ChatAnthropic, optional): Custom Claude model instance

**Returns:** Dictionary with `changed_files` and `summary` keys

## License

MIT License