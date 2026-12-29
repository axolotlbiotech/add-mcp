import pytest

from add_mcp.exceptions import AddMcpError
from add_mcp.sources.base import resolve_source
from add_mcp.sources.github import parse_github


@pytest.mark.parametrize("url", ["owner/repo", "https://github.com/owner/repo",
                                 "git+https://github.com/owner/repo.git"])
def test_git(url):
    assert parse_github(url).requirement == "git+https://github.com/owner/repo.git"


def test_git_revision():
    git = parse_github("https://github.com/owner/repo/tree/v1/pkg")
    assert git.requirement.endswith(".git@v1#subdirectory=pkg")


def test_python(tmp_path):
    script = tmp_path / "server.py"
    script.touch()
    server = resolve_source(str(script), None, ["hello"], {"A": "b"})
    assert server.args[-2:] == [str(script), "hello"]
    assert server.env == {"A": "b"}


def test_package():
    server = resolve_source("my-dist", None, ["--port"], {}, executable="my-cli")
    assert server.args == ["--from", "my-dist", "my-cli", "--port"]


def test_remote():
    assert resolve_source("https://example.com/sse", None, [], {}).transport == "sse"
    assert resolve_source("https://example.com/mcp", None, [], {}, "http").transport == "http"
    with pytest.raises(AddMcpError):
        resolve_source("https://example.com/mcp", None, ["x"], {})
