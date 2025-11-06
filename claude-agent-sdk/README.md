# Claude Agent SDK Demo

A demonstration project showcasing the Claude Agent SDK, which enables autonomous agents built on Anthropic's Claude models to perform developer tasks.

## Overview

This repository contains an example of how to use the Claude Agent SDK to create an autonomous agent that can inspect and modify files within a repository. The agent is configured with a comprehensive set of developer tools and operates in auto-approval mode for efficient file edits.

## Features

- **Autonomous Task Execution** - Complete tasks by invoking available tools autonomously
- **File Operations** - Read, write, edit, and search files
- **Shell Access** - Execute bash commands and manage processes
- **Web Integration** - Fetch and search web content
- **Code Search** - Find code patterns across your repository
- **Task Management** - Built-in task tracking and management tools

## Available Tools

The agent has access to tools for:
- File operations (Read, Write, Edit, Glob)
- Code search and analysis (Grep)
- Shell execution (Bash, BashOutput, KillBash)
- Web utilities (WebFetch, WebSearch)
- Task management (TodoWrite)
- Planning and execution

## Usage

Run a task against a repository:

```python
from agent import run_modify_task

result = run_modify_task(
    task="Your task description here",
    repo_path="path/to/repository",
    model="haiku"  # Optional: haiku, sonnet, or opus
)
```

The agent returns a JSON response with:
- `changed_files` - List of modified files
- `summary` - Explanation of changes

## Requirements

- Python 3.12
- claude-agent-sdk package

## Getting Started

1. Install dependencies:
```bash
uv sync
```

2. Run a task:
```bash
python agent.py
```

## Project Structure

- `agent.py` - Main agent configuration and execution
- `pyproject.toml` - Project metadata and dependencies
