from ..base import Adapter

ADAPTER = Adapter(
    'kilo-code', '{config}/kilo/kilo.json', 'kilo.json',
    ('mcp',), 'json', 'opencode', '{config}/kilo',
)
