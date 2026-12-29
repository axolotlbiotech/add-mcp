from ..base import Adapter

ADAPTER = Adapter(
    'opencode', '{config}/opencode/opencode.jsonc', 'opencode.jsonc',
    ('mcp',), 'json', 'opencode', '{config}/opencode',
)
