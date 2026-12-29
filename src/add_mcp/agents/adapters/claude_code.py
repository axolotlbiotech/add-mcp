from ..base import Adapter

ADAPTER = Adapter(
    'claude-code', '{home}/.claude.json', '.mcp.json',
    ('mcpServers',), 'json', 'standard', '{home}/.claude',
)
