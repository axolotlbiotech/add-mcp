from pathlib import Path
import sys

from ..models import Server
from ..exceptions import AddMcpError


def local_server(source: str, name: str | None, args: list[str], env: dict[str, str]) -> Server:
    path = Path(source).expanduser().resolve()
    if not path.is_file() or path.suffix.lower() != ".py":
        raise AddMcpError(f"Python script not found: {path}")
    return Server(name or path.stem, "stdio", sys.executable, [str(path), *args], env)
