from ..base import Adapter

ADAPTER = Adapter(
    'cline-cli', '{home}/.cline/data/settings/cline_mcp_settings.json', None,
    ('mcpServers',), 'json', 'cline', '{home}/.cline',
)
