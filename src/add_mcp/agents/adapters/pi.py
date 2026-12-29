from ..base import Adapter

ADAPTER = Adapter(
    'pi', '{home}/.pi/agent/mcp.json', '.pi/mcp.json',
    ('mcpServers',), 'json', 'infer', '{home}/.pi/agent',
)
