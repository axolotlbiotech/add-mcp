from ..base import Adapter

ADAPTER = Adapter(
    'cursor', '{home}/.cursor/mcp.json', '.cursor/mcp.json',
    ('mcpServers',), 'json', 'infer', '{home}/.cursor',
)
