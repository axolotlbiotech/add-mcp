from ..base import Adapter

ADAPTER = Adapter(
    'kiro-cli', '{home}/.kiro/settings/mcp.json', '.kiro/settings/mcp.json',
    ('mcpServers',), 'json', 'infer', '{home}/.kiro',
)
