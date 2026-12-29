from ..base import Adapter

ADAPTER = Adapter(
    'amp', '{config}/amp/settings.json', '.amp/settings.json',
    ('amp', 'mcpServers'), 'json', 'infer', '{config}/amp',
)
