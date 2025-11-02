# AI Agent Bootstrap

A collection of Python templates for rapidly bootstrapping AI agent projects. Features pre-built templates for common **agentic workflows** and a **simple evaluation toolkit**.

Developing new AI agents often means repeating the same setup: wiring prompts, orchestrating steps, and writing evals. This repo provides templates to get a prototype up and evaluated in minutes.

## Bootstraps available

- **Pre-built agent templates** for:
  - Claude Agent SDK (Claude Code)
  - LangChain Agent
  - LangGraph Agent
  - PydanticAI Agent
  - mini-SWE Agent
- **Simple Eval** — a minimal evaluation framework for text-generation agents

## Repo structure
```
.
├── claude-agent-sdk
├── langchain-agent
├── langchain-deep-agent
├── langgraph-agent
├── mini-swe-agent
├── pydantic-ai-agent
├── simple-eval
└── README.md
```


## Agents 

Each agent directory is a self-contained bootstrap.


### Agents quickstart

Pick an agent and run it:

```bash
cd mini-swe-agent
uv sync
uv run python cli.py --task="Generate a Python function that computes Fibonacci numbers"
```


### Agent directory layout

All agents share this structure:

[agent-name]/
├── workflow.py   # defines the overall workflow and agent steps
├── prompts.py    # stores system and user prompts
├── tools.py      # defines helper tools or API wrappers
└── cli.py        # CLI entry point for running the agent



## Evaluation framework: Simple Eval

The simple-eval module provides a minimal framework for evaluating agent outputs.
It supports multiple metrics and flexible ground truth types (string, file, number).


### Quickstart

To run:
```
cd simple-eval
uv run python cli.py
```

Modify the test cases to meet your needs.

### Structure
```
simple-eval/
├── cli.py
├── metrics.py
└── eval_cases/
    ├── case1/
    │   └── metadata.yaml
    └── case2/
        └── metadata.yaml
```

### Example `metadata.yaml`:
```
- run_command: cd ./files/ && python cli.py --task="sort and combine all the files in this folder"
  metrics: ['llm_as_judge', 'string_distance']
  ground_truth:
    type: file  # options: file|string|number
    value: answer.txt
```


## Philosophy

Each example here is intentionally minimal — meant as a reproducible bootstrap.

The goal is to lower the startup cost for new ideas and make it easy to compare agent architectures.

## License

MIT License

