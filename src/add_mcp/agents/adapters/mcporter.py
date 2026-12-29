from ..base import Adapter

ADAPTER = Adapter(
    'mcporter', '{home}/.mcporter/mcporter.json', 'config/mcporter.json',
    ('mcpServers',), 'json', 'standard', '{home}/.mcporter',
)
