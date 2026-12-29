from ..base import Adapter

ADAPTER = Adapter(
    'gemini-cli', '{home}/.gemini/settings.json', '.gemini/settings.json',
    ('mcpServers',), 'json', 'standard', '{home}/.gemini',
)
