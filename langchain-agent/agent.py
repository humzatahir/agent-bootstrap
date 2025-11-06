import json
from typing import Any, Dict, Optional

from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic
from langchain_community.agent_toolkits import FileManagementToolkit


def build_modify_agent(repo_path: str, model: Optional[ChatAnthropic] = None):
    """Create a single agent that can read, list, and write files inside repo_path."""
    if model is None:
        model = ChatAnthropic(model="claude-haiku-4-5", temperature=0)

    tools = FileManagementToolkit(
        root_dir=repo_path,
        selected_tools=["read_file", "write_file", "list_directory"],
    ).get_tools()

    return create_agent(
        model=model,
        tools=tools,
        system_prompt=(
            "You are a helpful software engineer. Use the provided tools to inspect or edit files.\n"
            "Always respond with JSON containing:\n"
            "  - changed_files: list of paths you modified\n"
            "  - summary: short explanation of what you changed"
        ),
    )


def run_modify_task(
    task: str,
    repo_path: str,
    model: Optional[ChatAnthropic] = None,
) -> Dict[str, Any]:
    """Send a single task to the modify agent and parse its JSON reply."""
    agent = build_modify_agent(repo_path=repo_path, model=model)
    prompt = (
        f"TASK:\n{task}\n\n"
        f"You can read files, list directories, and write files inside: {repo_path}\n"
        "Provide the required JSON response once you complete the work."
    )

    state = agent.invoke({"messages": [{"role": "user", "content": prompt}]})
    content = state["messages"][-1].content

    try:
        return json.loads(content)
    except (TypeError, json.JSONDecodeError):
        return {"raw_response": content}


if __name__ == "__main__":
    TASK = "Add a short README.md that explains this repository."
    REPO_PATH = "."
    result = run_modify_task(TASK, REPO_PATH)
    print(json.dumps(result, indent=2, ensure_ascii=False))
