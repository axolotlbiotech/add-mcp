from ..base import Adapter

ADAPTER = Adapter(
    'grok-build', '{home}/.grok/config.toml', '.grok/config.toml',
    ('mcp_servers',), 'toml', 'infer', '{home}/.grok',
)
