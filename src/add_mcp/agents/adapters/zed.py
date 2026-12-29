from ..base import Adapter

ADAPTER = Adapter(
    'zed', '{zed}/settings.json', '.zed/settings.json',
    ('context_servers',), 'json', 'zed', '{zed}',
)
