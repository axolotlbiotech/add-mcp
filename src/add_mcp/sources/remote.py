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
    label = url.hostname.split(".")[0] if url.path.rstrip("/") in ("", "/mcp", "/sse") else url.path.rstrip("/").split("/")[-1]
    return Server(name or label, kind, url=source)
