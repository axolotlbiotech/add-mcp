from ..base import Adapter

ADAPTER = Adapter(
    'codex', '{home}/.codex/config.toml', '.codex/config.toml',
    ('mcp_servers',), 'toml', 'codex', '{home}/.codex',
)
