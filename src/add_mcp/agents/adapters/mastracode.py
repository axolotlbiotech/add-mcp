from ..base import Adapter

ADAPTER = Adapter(
    'mastracode', '{home}/.mastracode/mcp.json', '.mastracode/mcp.json',
    ('mcpServers',), 'json', 'infer', '{home}/.mastracode',
)
