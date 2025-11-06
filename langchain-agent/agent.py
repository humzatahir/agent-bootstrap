import json
from pathlib import Path

import typer
from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic
from langchain_community.agent_toolkits import FileManagementToolkit

# Simple, visible defaults
MODEL_NAME = "claude-haiku-4-5"
TEMPERATURE = 0

app = typer.Typer(help="Run a single modify task with a LangChain agent.")


def build_agent(repo_path: Path):
    """Create one agent with read/list/write tools scoped to repo_path."""
    if not repo_path.exists() or not repo_path.is_dir():
        raise ValueError(f"Path must exist and be a directory: {repo_path}")

    model = ChatAnthropic(model=MODEL_NAME, temperature=TEMPERATURE)
    tools = FileManagementToolkit(root_dir=str(repo_path)).get_tools()

    system_prompt = (
        "You are a helpful software engineer. Use the tools to inspect or edit files.\n"
        "Always reply with JSON containing:\n"
        "  - changed_files: list of paths you modified\n"
        "  - summary: short explanation of what you changed"
    )

    return create_agent(model=model, tools=tools, system_prompt=system_prompt)


def run_once(task: str, repo_path: Path) -> dict:
    """Send one task to the agent and try to parse its JSON reply."""
    if not task.strip():
        raise ValueError("Task cannot be empty.")

    agent = build_agent(repo_path)

    prompt = (
        f"TASK:\n{task}\n\n"
        f"You can read files, list directories, and write files inside: {repo_path}\n"
        "Provide the required JSON response once you complete the work."
    )

    # Agent returns a state dict containing messages; we grab the last content
    state = agent.invoke({"messages": [{"role": "user", "content": prompt}]})
    messages = state.get("messages", [])
    content = (messages[-1].content if messages else "") or ""

    # Best-effort JSON parsing with a clear fallback
    try:
        return json.loads(content)
    except Exception:
        return {"raw_response": content}


@app.command()
def run(
    task: str = typer.Argument(..., help="Instruction for the agent."),
    repo_path: Path = typer.Option(Path("."), "--repo-path", "-r", help="Directory the agent can access."),
):
    """Execute a single task and print the agent's structured response."""
    try:
        result = run_once(task, repo_path)
        typer.echo(json.dumps(result, indent=2, ensure_ascii=False))
    except Exception as e:
        # Keep error handling simple and obvious for learners
        typer.echo(json.dumps({"error": str(e)}, indent=2), err=True)
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
