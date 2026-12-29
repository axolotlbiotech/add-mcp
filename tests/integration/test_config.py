import json
from pathlib import Path
import pytest
from add_mcp.agents.registry import AGENTS
from add_mcp.config.manager import update
from add_mcp.models import Server
from add_mcp.exceptions import AddMcpError


@pytest.fixture
def home(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / ".config"))
    monkeypatch.setenv("APPDATA", str(tmp_path / "AppData"))
    for key in ("CODEX_HOME", "COPILOT_HOME", "GROK_HOME", "HERMES_HOME", "JUNIE_HOME",
                "KIMI_CODE_HOME", "PI_CODING_AGENT_DIR", "OPENCLAW_CONFIG_PATH", "CLINE_DIR"):
        monkeypatch.delenv(key, raising=False)
    return tmp_path


@pytest.mark.parametrize("name", list(AGENTS))
def test_global_adapter(home, name):
    adapter = AGENTS[name]
    path, changed, _ = update(adapter, Server("test", "stdio", "python", ["a"], {"X": "1"}),
                              "global", home, False)
    assert path.is_relative_to(home)
    assert changed and path.exists()
    _, changed, _ = update(adapter, Server("test", "stdio", "python", ["a"], {"X": "1"}),
                           "global", home, False)
    assert not changed


@pytest.mark.parametrize("name", [n for n, a in AGENTS.items() if a.project_path])
def test_project_adapter(home, name):
    adapter = AGENTS[name]
    path, _, _ = update(adapter, Server("test", "http", url="https://example.com/mcp"),
                        "project", home, True)
    assert not path.exists()


def test_preserve_and_conflict(home):
    path = home / ".cursor/mcp.json"
    path.parent.mkdir()
    path.write_text(json.dumps({"other": 42, "mcpServers": {"old": {"command": "x"}}}))
    server = Server("new", "stdio", "python")
    update(AGENTS["cursor"], server, "global", home, False)
    data = json.loads(path.read_text())
    assert data["other"] == 42 and "old" in data["mcpServers"]
    with pytest.raises(AddMcpError):
        update(AGENTS["cursor"], Server("new", "stdio", "other"), "global", home, False)
