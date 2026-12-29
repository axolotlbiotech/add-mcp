"""Read and atomically update agent configuration documents."""
import json
import os
import tempfile
from pathlib import Path

import json5
import tomlkit
from ruamel.yaml import YAML

from ..agents.base import Adapter
from ..exceptions import AddMcpError
from ..models import Server


def update(adapter: Adapter, server: Server, scope: str, cwd: Path, dry_run: bool) -> tuple[Path, bool, str]:
    path = adapter.path(scope, cwd)
    try:
        source = path.read_text(encoding="utf-8-sig") if path.exists() else ""
        yaml = YAML()
        if adapter.format == "toml":
            doc = tomlkit.parse(source)
        elif adapter.format == "yaml":
            doc = yaml.load(source) if source.strip() else {}
        else:
            doc = json5.loads(source) if source.strip() else {}
        if not isinstance(doc, dict) and not hasattr(doc, "keys"):
            raise AddMcpError(f"{path} must contain a configuration object")
        node = doc
        keys = adapter.key
        if adapter.name == "github-copilot-cli" and scope == "project" and "mcpServers" not in doc:
            if doc and all(isinstance(v, dict) and any(k in v for k in ("command", "url", "type"))
                           for v in doc.values()):
                keys = ()
            elif "servers" in doc:
                raise AddMcpError(f"{path} uses VS Code's servers key")
        for key in keys:
            if key not in node:
                node[key] = {}
            node = node[key]
            if not hasattr(node, "keys"):
                raise AddMcpError(f"{path}: {key} must be an object")
        entry = adapter.entry(server, scope)
        if server.name in node:
            if node[server.name] == entry:
                return path, False, ""
            raise AddMcpError(f"{path}: server {server.name!r} already exists; choose another --name")
        node[server.name] = entry
        if adapter.format == "toml":
            result = tomlkit.dumps(doc)
        elif adapter.format == "yaml":
            from io import StringIO
            stream = StringIO()
            yaml.dump(doc, stream)
            result = stream.getvalue()
        else:
            result = json.dumps(doc, indent=2, ensure_ascii=False) + "\n"
        if not dry_run:
            path.parent.mkdir(parents=True, exist_ok=True)
            # Replace atomically and retain permissions of existing files.
            mode = path.stat().st_mode & 0o777 if path.exists() else 0o600
            fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".add-mcp-")
            try:
                with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
                    f.write(result)
                os.chmod(tmp, mode)
                os.replace(tmp, path)
            finally:
                if os.path.exists(tmp):
                    os.unlink(tmp)
        return path, True, result
    except AddMcpError:
        raise
    except Exception as exc:
        raise AddMcpError(f"Could not update {path} ({type(exc).__name__}); check its format and permissions") from exc
