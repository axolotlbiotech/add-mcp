from ..base import Adapter

ADAPTER = Adapter(
    'kimi-code', '{home}/.kimi-code/mcp.json', '.kimi-code/mcp.json',
    ('mcpServers',), 'json', 'transport', '{home}/.kimi-code',
)
