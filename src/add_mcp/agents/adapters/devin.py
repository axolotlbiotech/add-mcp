from ..base import Adapter

ADAPTER = Adapter(
    'devin', '{devin}/mcp_config.json', '.devin/mcp_config.json',
    ('mcpServers',), 'json', 'transport', '{devin}',
)
