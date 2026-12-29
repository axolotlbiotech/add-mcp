from ..base import Adapter

ADAPTER = Adapter(
    'factory-droid', '{home}/.factory/mcp.json', '.factory/mcp.json',
    ('mcpServers',), 'json', 'factory', '{home}/.factory',
)
