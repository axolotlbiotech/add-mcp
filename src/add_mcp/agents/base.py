import os
import sys
from dataclasses import dataclass
from pathlib import Path

from ..exceptions import AddMcpError
from ..models import Server


@dataclass(frozen=True)
class Adapter:
    name: str
    global_path: str
    project_path: str | None
    key: tuple[str, ...] = ("mcpServers",)
    format: str = "json"
    style: str = "standard"
    detect: str | None = None

    def expand(self, value: str) -> Path:
        home = Path.home()
        support = (Path(os.environ.get("APPDATA", home / "AppData/Roaming"))
                   if sys.platform == "win32" else home / "Library/Application Support"
                   if sys.platform == "darwin" else Path(os.environ.get("XDG_CONFIG_HOME", home / ".config")))
        config = Path(os.environ.get("XDG_CONFIG_HOME", home / ".config"))
        tokens = {"home": str(home), "support": str(support), "config": str(config),
                  "zed": str(support / ("Zed" if sys.platform in ("win32", "darwin") else "zed")),
                  "goose": str(support / "Block/goose/config/config.yaml" if sys.platform == "win32"
                               else config / "goose/config.yaml"),
                  "devin": str(support / "devin" if sys.platform == "win32" else config / "devin")}
        overrides = {
            "codex": ("CODEX_HOME", ".codex"),
            "cline-cli": ("CLINE_DIR", ".cline"),
            "github-copilot-cli": ("COPILOT_HOME", ".copilot"),
            "grok-build": ("GROK_HOME", ".grok"),
            "hermes": ("HERMES_HOME", ".hermes"),
            "junie": ("JUNIE_HOME", ".junie"),
            "kimi-code": ("KIMI_CODE_HOME", ".kimi-code"),
            "pi": ("PI_CODING_AGENT_DIR", ".pi/agent"),
        }
        if self.name in overrides:
            variable, default = overrides[self.name]
            root = Path(os.environ.get(variable) or home / default).expanduser()
            value = value.replace("{home}/" + default, str(root))
            if self.detect == "{home}/" + default:
                value = value.replace("{home}/" + default, str(root))
        if self.name == "openclaw" and os.environ.get("OPENCLAW_CONFIG_PATH"):
            return Path(os.environ["OPENCLAW_CONFIG_PATH"]).expanduser()
        if self.name == "openclaw" and os.environ.get("OPENCLAW_STATE_DIR"):
            return Path(os.environ["OPENCLAW_STATE_DIR"]).expanduser() / "openclaw.json"
        value = value.format_map(tokens)
        return Path(os.path.expandvars(value)).expanduser()

    def path(self, scope: str, cwd: Path) -> Path:
        if scope == "project":
            if not self.project_path:
                raise AddMcpError(f"{self.name} supports global scope only")
            base = cwd / self.project_path
        else:
            base = self.expand(self.global_path)
        alternatives = {
            "amp": [Path(str(base) + "c")],
            "opencode": [base.with_suffix(".json"), cwd / ".opencode/opencode.jsonc",
                         cwd / ".opencode/opencode.json"] if scope == "project" else [base.with_suffix(".json")],
            "kilo-code": ([cwd / p for p in (".kilo/kilo.jsonc", ".kilo/kilo.json",
                           ".kilocode/kilo.jsonc", ".kilocode/kilo.json", "kilo.jsonc")]
                          if scope == "project" else [base.with_suffix(".jsonc")]),
            "github-copilot-cli": [cwd / ".github/mcp.json"] if scope == "project" else [],
            "mcporter": [base.with_suffix(".jsonc")] if scope == "global" else [],
        }.get(self.name, [])
        for candidate in [base, *alternatives]:
            if candidate.exists():
                return candidate
        return base

    def detected(self, scope: str, cwd: Path) -> bool:
        if scope == "project":
            return bool(self.project_path and (self.path(scope, cwd).exists()
                         or (cwd / self.project_path).parent.exists()
                         and (cwd / self.project_path).parent != cwd))
        return self.expand(self.detect or self.global_path).exists()

    def entry(self, server: Server, scope: str) -> dict:
        if self.name == "claude-desktop" and server.transport != "stdio":
            raise AddMcpError("Claude Desktop configuration supports only stdio servers")
        local = server.transport == "stdio"
        std = {"command": server.command, "args": server.args}
        if server.env:
            std["env"] = server.env
        remote = {"url": server.url}
        style = self.style
        if style == "opencode":
            if local:
                return {"type": "local", "command": [server.command, *server.args],
                        "environment": server.env, "enabled": True}
            return {**remote, "type": "remote", "enabled": True}
        if style == "fx":
            if local:
                result = {"type": "local", "command": [server.command, *server.args], "enabled": True}
                if server.env:
                    result["environment"] = server.env
                return result
            return {**remote, "type": server.transport, "enabled": True}
        if style == "goose":
            if local:
                return {"name": server.name, "description": "", "cmd": server.command,
                        "args": server.args, "enabled": True, "envs": server.env,
                        "type": "stdio", "timeout": 300}
            return {"name": server.name, "description": "", "type": "sse" if server.transport == "sse"
                    else "streamable_http", "uri": server.url, "headers": {}, "enabled": True, "timeout": 300}
        if style == "zed":
            return {"source": "custom", **std, "env": server.env} if local else {
                "source": "custom", "type": server.transport, **remote, "headers": {}}
        if style == "cline":
            return {**std, "disabled": False} if local else {
                **remote, "type": "sse" if server.transport == "sse" else "streamableHttp", "disabled": False}
        if style == "antigravity":
            return std if local else {"serverUrl": server.url}
        if style == "transport":
            return {**(std if local else remote), "transport": server.transport}
        if style == "openclaw":
            return std if local else {**remote, "transport": "sse" if server.transport == "sse" else "streamable-http"}
        if style == "factory":
            return {**std, "type": "stdio"} if local else {**remote, "type": server.transport}
        if style == "copilot":
            result = {**(std if local else remote), "type": server.transport}
            if scope == "global":
                result["tools"] = ["*"]
            return result
        if style == "codex":
            if local:
                return std
            # Codex uses HTTP for remote servers and cannot represent legacy SSE.
            if server.transport == "sse":
                raise AddMcpError("Codex does not support legacy SSE; use an HTTP MCP endpoint")
            return remote
        if style == "infer":
            return std if local else remote
        return std if local else {**remote, "type": server.transport}
