from pathlib import Path

from .agents.registry import AGENTS
from .config.manager import update
from .exceptions import AddMcpError
from .models import Server


def install(server: Server, agents: list[str], scope: str, cwd: Path,
            dry_run: bool = False) -> list[tuple[Path, bool, str]]:
    for name in agents:
        if name not in AGENTS:
            raise AddMcpError(f"Unknown agent: {name}")
        AGENTS[name].path(scope, cwd)
    return [update(AGENTS[name], server, scope, cwd, dry_run) for name in agents]
