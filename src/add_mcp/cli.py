import argparse
from importlib.metadata import version, PackageNotFoundError
from pathlib import Path
import sys

from .agents.registry import AGENTS
from .core import install
from .exceptions import AddMcpError
from .sources import resolve_source


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="add-mcp", description="Add an MCP server to AI agents")
    parser.add_argument("source")
    parser.add_argument("-a", "--agent", action="append", choices=AGENTS, default=[])
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--scope", choices=["global", "project"], default="global")
    parser.add_argument("--name")
    parser.add_argument("--env", action="append", default=[], metavar="KEY=VALUE")
    parser.add_argument("--arg", action="append", default=[])
    parser.add_argument("--transport", choices=["stdio", "http", "sse"])
    parser.add_argument("--executable", help="Python package console script name")
    parser.add_argument("-y", "--yes", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("-v", "--verbose", action="store_true")
    try:
        release = version("add-mcp")
    except PackageNotFoundError:
        release = "0.1.0"
    parser.add_argument("--version", action="version", version=release)
    options = parser.parse_args(argv)
    try:
        if options.all and options.agent:
            raise AddMcpError("Choose --all or --agent")
        env = {}
        for value in options.env:
            key, sep, val = value.partition("=")
            if not sep or not key.isidentifier():
                raise AddMcpError("Environment variables must be KEY=VALUE")
            env[key] = val
        server = resolve_source(options.source, options.name, options.arg, env,
                                options.transport, options.executable)
        cwd = Path.cwd()
        detected = [name for name, agent in AGENTS.items() if agent.detected(options.scope, cwd)]
        selected = list(dict.fromkeys(options.agent))
        if options.all or (not selected and options.yes):
            selected = detected
        elif not selected:
            if not sys.stdin.isatty():
                raise AddMcpError("No interactive terminal; specify --agent or --all")
            choices = detected or list(AGENTS)
            for i, name in enumerate(choices, 1):
                print(f"{i}. {name}")
            answer = input("Select agent numbers separated by commas, or all: ").strip()
            if answer == "all":
                selected = choices
            else:
                try:
                    indexes = [int(x.strip()) for x in answer.split(",")]
                    if any(i < 1 or i > len(choices) for i in indexes):
                        raise ValueError
                    selected = list(dict.fromkeys(choices[i - 1] for i in indexes))
                except ValueError as exc:
                    raise AddMcpError("Invalid agent selection") from exc
        if not selected:
            raise AddMcpError("No agents detected; specify --agent explicitly")
        results = install(server, selected, options.scope, cwd, options.dry_run)
        for path, changed, content in results:
            status = "unchanged" if not changed else "would update" if options.dry_run else "updated"
            print(f"{status}: {path}")
            if options.verbose and options.dry_run and changed:
                print(content)
        return 0
    except (AddMcpError, OSError, EOFError, KeyboardInterrupt) as exc:
        print(f"add-mcp: {exc or 'cancelled'}", file=sys.stderr)
        return 1
