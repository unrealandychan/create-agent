"""CLI entry point for create-agent."""

import sys
import os
import shutil
import argparse
from pathlib import Path
from importlib.resources import files


AGENT_TYPES = ["single", "multi", "voice"]

BANNER = """
  ╔═══════════════════════════════════════╗
  ║        create-agent  🤖               ║
  ║  Bootstrap an OpenAI Agents project   ║
  ╚═══════════════════════════════════════╝
"""


def copy_dir(src: Path, dst: Path, vars: dict) -> None:
    dst.mkdir(parents=True, exist_ok=True)
    for entry in src.iterdir():
        # _dot_gitignore → .gitignore
        dst_name = ("." + entry.name[5:]) if entry.name.startswith("_dot_") else entry.name
        dst_path = dst / dst_name
        if entry.is_dir():
            copy_dir(entry, dst_path, vars)
        else:
            content = entry.read_text(encoding="utf-8")
            for k, v in vars.items():
                content = content.replace("{{" + k + "}}", v)
            dst_path.write_text(content, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="create-agent",
        description="Bootstrap an OpenAI Agents SDK project",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
examples:
  uvx create-agent my-project
  uvx create-agent support-bot --type multi
  uvx create-agent voice-assistant --type voice
        """,
    )
    parser.add_argument("project_name", help="Name of the project directory to create")
    parser.add_argument(
        "--type",
        choices=AGENT_TYPES,
        default="single",
        help="Agent type: single (default) | multi | voice",
    )
    args = parser.parse_args()

    project_name = args.project_name
    agent_type = args.type
    dest = Path.cwd() / project_name

    print(BANNER)

    if dest.exists():
        print(f"❌  Directory already exists: {dest}")
        sys.exit(1)

    # Template root is bundled inside the package
    template_root = files("create_agent").joinpath("templates")
    base_src = Path(str(template_root / "base"))
    type_src = Path(str(template_root / agent_type))

    vars = {"PROJECT_NAME": project_name, "AGENT_TYPE": agent_type}

    print(f"🤖  Creating {agent_type} agent project: {project_name}\n")
    copy_dir(base_src, dest, vars)
    copy_dir(type_src, dest, vars)

    print(f"✅  Done! Your project is ready.\n")
    print(f"   cd {project_name}")
    print(f"   cp .env.example .env   # add your OPENAI_API_KEY")
    print(f"   uv sync                # install Python deps")
    print(f"   uv run main.py         # run your agent")
    print(f"")
    print(f"📖  See README.md for full docs.")
    print(f"")
