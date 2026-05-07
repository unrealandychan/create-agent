# Copilot Instructions for {{PROJECT_NAME}}

## What this project is

An agentic AI workflow built with the **OpenAI Agents SDK** (`openai-agents` package).
Type: **{{AGENT_TYPE}}**

## Key primitives

- `Agent` — defines an AI agent with instructions, tools, and optional handoffs
- `Runner.run()` / `Runner.run_sync()` — executes an agent against an input
- `@function_tool` — decorator that turns a Python function into a tool the agent can call
- `handoff()` — passes control from one agent to another

## Project layout

- `main.py` — entry point, run with `uv run main.py`
- `agents/` — Agent definitions
- `tools/` — `@function_tool` functions
- `tests/` — pytest tests

## How to run

```bash
uv run main.py
```

## Common tasks (just ask Copilot)

- "Add a tool that searches the web"
- "Add a second agent and create a handoff from the first"
- "Add a guardrail that rejects off-topic questions"
- "Write a test for the main agent"
- "Stream the output token by token"
- "Add conversation memory using a Session"

## Code style

- Python 3.11+, type hints on all functions
- `async/await` preferred for agent runs
- Tools must have a docstring (used as the tool description by the SDK)
- `uv run ruff format .` before committing
