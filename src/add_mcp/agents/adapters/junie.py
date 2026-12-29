from ..base import Adapter

ADAPTER = Adapter(
    'junie', '{home}/.junie/mcp/mcp.json', '.junie/mcp/mcp.json',
    ('mcpServers',), 'json', 'infer', '{home}/.junie',
)
