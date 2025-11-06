import asyncio
import json
from dataclasses import asdict, dataclass, is_dataclass
from pprint import pprint
from typing import Any, Dict, Optional

from claude_agent_sdk import (
    query,
    ClaudeAgentOptions,
    AssistantMessage,
    TextBlock,
    ResultMessage,
)

# All built-ins minus the Jupyter/Notebook tool
ALL_NON_NOTEBOOK_TOOLS = [
    "Task",
    "Bash",
    "Edit",
    "Read",
    "Write",
    "Glob",
    "Grep",
    "WebFetch",
    "WebSearch",
    "TodoWrite",
    "BashOutput",
    "KillBash",
    "ExitPlanMode",
    "ListMcpResources",
    "ReadMcpResource",
]


@dataclass
class ModifyAgentConfig:
    repo_path: str
    model: Optional[str] = None  # e.g. "haiku", "sonnet", "opus"


def _make_options(cfg: ModifyAgentConfig) -> ClaudeAgentOptions:
    return ClaudeAgentOptions(
        allowed_tools=ALL_NON_NOTEBOOK_TOOLS,
        permission_mode="acceptEdits",  # auto-approve file edits
        cwd=cfg.repo_path,
        model=cfg.model,
        setting_sources=None,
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
    model: Optional[str] = None,
) -> Dict[str, Any]:
    cfg = ModifyAgentConfig(repo_path=repo_path, model=model)
    options = _make_options(cfg)

    user_prompt = (
        f"TASK:\n{task}\n\n"
        f"You can use the enabled tools inside: {repo_path}\n"
        "Provide the required JSON response once you complete the work."
    )

    async def collect_response() -> str:
        last_text: str = ""
        async for message in query(prompt=user_prompt, options=options):
            if hasattr(message, "model_dump"):
                pprint(message.model_dump())
            elif is_dataclass(message):
                pprint(asdict(message))
            else:
                pprint({"message": repr(message)})
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, TextBlock):
                        last_text = block.text
            elif isinstance(message, ResultMessage) and message.result:
                last_text = message.result
        return last_text

    result_text = asyncio.run(collect_response())

    try:
        return json.loads(result_text)
    except (TypeError, json.JSONDecodeError):
        return {"raw_response": result_text}


if __name__ == "__main__":
    TASK = "Add a short README.md that explains this repository."
    REPO_PATH = "."
    output = run_modify_task(TASK, REPO_PATH, model="haiku")
    print(json.dumps(output, indent=2, ensure_ascii=False))
