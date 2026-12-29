from ..base import Adapter

ADAPTER = Adapter(
    'vscode', '{support}/Code/User/mcp.json', '.vscode/mcp.json',
    ('servers',), 'json', 'standard', '{support}/Code/User',
)
