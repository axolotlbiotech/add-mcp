from dataclasses import dataclass, field
from typing import Literal

Transport = Literal["stdio", "http", "sse"]


@dataclass
class Server:
    name: str
    transport: Transport
    command: str | None = None
    args: list[str] = field(default_factory=list)
    env: dict[str, str] = field(default_factory=dict)
    url: str | None = None

    def __post_init__(self) -> None:
        if self.transport == "stdio" and not self.command:
            raise ValueError("stdio requires a command")
        if self.transport != "stdio" and not self.url:
            raise ValueError("remote transport requires a URL")
