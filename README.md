# AI Agent Bootstrap

Minimal agent starters for getting projects off the ground fast.

## Agents supported
- `claude-agent-sdk`: Async Claude Agent SDK example that streams results and returns JSON about the changes it made.
- `langchain-agent`: LangChain + Claude setup with basic file management tools for repo edits.

## Quickstart
1. `cd` into either agent folder.
2. Install deps with `uv sync`.
3. Run the scaffold via `uv run python agent.py`, then tweak the `TASK` and `REPO_PATH` constants inside `agent.py` to target your project.

## License
MIT License
