from pathlib import Path

from ..exceptions import AddMcpError
from ..models import Server, Transport
from .github import github_server
from .local import local_server
from .pypi import package_server
from .remote import remote_server


def resolve_source(source: str, name: str | None, args: list[str], env: dict[str, str],
                   transport: Transport | None = None, executable: str | None = None) -> Server:
    if source.startswith(("https://github.com/", "git+https://github.com/")) or (
        "/" in source and not "://" in source and not source.startswith((".", "/"))
        and not source.endswith(".py")
    ):
        if transport not in (None, "stdio"):
            raise AddMcpError("Git packages require stdio")
        return github_server(source, name, args, env, executable)
    if source.startswith(("https://", "http://")):
        if args or env or executable:
            raise AddMcpError("Remote endpoints do not accept execution options")
        return remote_server(source, name, transport)
    if transport not in (None, "stdio"):
        raise AddMcpError("Python servers require stdio")
    if source.endswith(".py") or Path(source).is_file():
        if executable:
            raise AddMcpError("--executable is only for packages")
        return local_server(source, name, args, env)
    return package_server(source, name, args, env, executable)
