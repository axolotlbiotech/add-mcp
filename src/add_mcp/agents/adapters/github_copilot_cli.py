from ..base import Adapter

ADAPTER = Adapter(
    'github-copilot-cli', '{home}/.copilot/mcp-config.json', '.mcp.json',
    ('mcpServers',), 'json', 'copilot', '{home}/.copilot',
)
