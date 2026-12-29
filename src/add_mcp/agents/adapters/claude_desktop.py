from ..base import Adapter

ADAPTER = Adapter(
    'claude-desktop', '{support}/Claude/claude_desktop_config.json', None,
    ('mcpServers',), 'json', 'standard', '{support}/Claude',
)
