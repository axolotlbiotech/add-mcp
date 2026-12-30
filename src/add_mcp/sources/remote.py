from urllib.parse import urlsplit

from ..exceptions import AddMcpError
from ..models import Server, Transport


def remote_server(source: str, name: str | None, transport: Transport | None) -> Server:
    url = urlsplit(source)
    if url.scheme not in ("http", "https") or not url.hostname or url.username:
        raise AddMcpError("Expected an HTTP(S) MCP endpoint without credentials")
    if transport == "stdio":
        raise AddMcpError("Remote endpoints cannot use stdio")
    # Endpoint names provide a non-invasive hint. Override with --transport when ambiguous.
    kind: Transport = transport or ("sse" if url.path.rstrip("/").endswith("/sse") else "http")
    path_parts = [part for part in url.path.split("/") if part]
    if path_parts and path_parts[-1].lower() not in {"mcp", "sse"}:
        label = path_parts[-1]
    else:
        host_parts = url.hostname.split(".")
        # Hosted MCP endpoints commonly use mcp.<service>.<domain>.
        if len(host_parts) > 2 and host_parts[0].lower() in {"mcp", "www"}:
            label = host_parts[1]
        else:
            label = host_parts[0]
    return Server(name or label, kind, url=source)
