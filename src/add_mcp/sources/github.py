from dataclasses import dataclass
import re
from urllib.parse import parse_qs, urlsplit, unquote

from ..exceptions import AddMcpError
from ..models import Server


@dataclass(frozen=True)
class GitSource:
    owner: str
    repo: str
    revision: str | None = None
    subdirectory: str | None = None

    @property
    def requirement(self) -> str:
        url = f"git+https://github.com/{self.owner}/{self.repo}.git"
        if self.revision:
            url += f"@{self.revision}"
        if self.subdirectory:
            url += f"#subdirectory={self.subdirectory}"
        return url


def parse_github(source: str) -> GitSource:
    raw = source.removeprefix("git+")
    if not raw.startswith("https://"):
        raw = "https://github.com/" + raw
    parts = urlsplit(raw)
    if parts.hostname != "github.com" or parts.username or parts.port:
        raise AddMcpError("Expected a public GitHub HTTPS repository")
    path = parts.path.strip("/").split("/")
    if len(path) < 2 or not all(re.fullmatch(r"[\w.-]+", x) for x in path[:2]):
        raise AddMcpError("Invalid GitHub repository")
    repo, sep, rev = path[1].partition("@")
    repo = repo.removesuffix(".git")
    sub = parse_qs(parts.fragment).get("subdirectory", [None])[0]
    rev = rev if sep else None
    if len(path) > 2:
        if len(path) < 4 or path[2] != "tree":
            raise AddMcpError("Use a repository URL or a /tree/ref URL")
        rev = unquote(path[3])
        if len(path) > 4:
            sub = "/".join(path[4:])
    if not repo or (sub and (".." in sub.split("/") or sub.startswith("/"))):
        raise AddMcpError("Invalid repository or subdirectory")
    return GitSource(path[0], repo, rev, sub)


def github_server(source: str, name: str | None, args: list[str], env: dict[str, str],
                  executable: str | None = None) -> Server:
    git = parse_github(source)
    return Server(name or git.repo, "stdio", "uvx",
                  ["--from", git.requirement, executable or git.repo, *args], env)
