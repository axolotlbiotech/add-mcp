import re

from ..exceptions import AddMcpError
from ..models import Server


def package_server(package: str, name: str | None, args: list[str],
                   env: dict[str, str], executable: str | None = None) -> Server:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*(?:==[A-Za-z0-9._+-]+)?", package):
        raise AddMcpError("Expected a Python distribution name, optionally pinned with ==")
    dist = package.split("==")[0]
    if executable:
        return Server(name or dist, "stdio", "uvx", ["--from", package, executable, *args], env)
    return Server(name or dist, "stdio", "uvx", ["--from", package, dist, *args], env)
