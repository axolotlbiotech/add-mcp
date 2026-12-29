from ..base import Adapter

ADAPTER = Adapter(
    'hermes', '{home}/.hermes/config.yaml', None,
    ('mcp_servers',), 'yaml', 'infer', '{home}/.hermes',
)
