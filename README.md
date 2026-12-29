# add-mcp

**Add MCP servers to your favorite AI coding agents with a single command.**

[![PyPI](https://img.shields.io/pypi/v/add-mcp)](https://pypi.org/project/add-mcp/)
[![Python](https://img.shields.io/pypi/pyversions/add-mcp)](https://pypi.org/project/add-mcp/)
[![License](https://img.shields.io/github/license/neon-solutions/add-mcp)](LICENSE)

Stop manually editing configuration files every time you want to add an MCP server.

**add-mcp** automatically detects your installed AI agents and configures MCP servers for them. Whether your server comes from PyPI, GitHub, a remote endpoint, or a local Python script, add-mcp handles the configuration for you.

Just run one command and you're ready to go.

## Quick Start

Make sure you have [Python 3.11+](https://www.python.org/) and [uv](https://docs.astral.sh/uv/) installed.

Add an MCP server:

```bash
uvx add-mcp package-name
```

That's it!

add-mcp detects your installed agents and lets you select where to register the server.

You can also target specific agents directly:

```bash
uvx add-mcp package-name -a cursor -a codex
```

Or automatically configure all detected supported agents:

```bash
uvx add-mcp package-name --all
```

## Supported MCP Sources

Install MCP servers from different sources using the same command.

### 1. PyPI Packages

Add MCP servers published on the Python Package Index.

```bash
uvx add-mcp package-name
```

add-mcp configures the server to run through `uvx`, without requiring a permanent installation in your Python environment.

If the package's executable has a different name from its distribution, specify it explicitly:

```bash
uvx add-mcp package-name --executable package-cli
```

### 2. GitHub Repositories

Install MCP servers directly from GitHub.

**Repository shorthand:**

```bash
uvx add-mcp owner/repository
```

**GitHub URL:**

```bash
uvx add-mcp https://github.com/owner/repository
```

**Git URL:**

```bash
uvx add-mcp git+https://github.com/owner/repository.git
```

You can also install a specific branch, tag, commit, or repository subdirectory.

```bash
uvx add-mcp https://github.com/owner/repository.git@main
```

```bash
uvx add-mcp https://github.com/owner/repository/tree/main/packages/server
```

Specify the executable when it differs from the repository or distribution name:

```bash
uvx add-mcp owner/repository --executable server-cli
```

### 3. Remote MCP Servers

Connect to remotely hosted MCP servers without installing anything locally.

```bash
uvx add-mcp https://mcp.example.com/mcp
```

Specify the transport when necessary:

```bash
uvx add-mcp https://example.com/sse --transport sse
```

Supported transports:

- **Streamable HTTP**
- **SSE (Server-Sent Events)**

Remote URLs ending in `/sse` default to SSE. Other URLs default to HTTP. You can override the default using `--transport`.

### 4. Local Python Scripts

Add MCP servers from local Python files.

```bash
uvx add-mcp ./server.py
```

The script is configured to run using the Python interpreter executing add-mcp.

## Supported AI Agents

add-mcp supports a wide range of AI coding agents and development environments.

| Agent | Supported |
|---|---|
| Amp | ✓ |
| Antigravity | ✓ |
| Cline | ✓ |
| Cline CLI | ✓ |
| Claude Code | ✓ |
| Claude Desktop | ✓ |
| Codex | ✓ |
| Cursor | ✓ |
| Devin | ✓ |
| Factory Droid | ✓ |
| fx | ✓ |
| Gemini CLI | ✓ |
| Goose | ✓ |
| GitHub Copilot CLI | ✓ |
| Grok Build | ✓ |
| Hermes | ✓ |
| Junie | ✓ |
| Kilo Code | ✓ |
| Kimi Code | ✓ |
| Kiro CLI | ✓ |
| Mastra Code | ✓ |
| MCPorter | ✓ |
| OpenClaw | ✓ |
| OpenCode | ✓ |
| Pi | ✓ |
| VS Code | ✓ |
| Windsurf | ✓ |
| Zed | ✓ |

See [Supported Agents](docs/supported-agents.md) for configuration paths and project-level support details.

**Special notes:**
- Claude Desktop supports local MCP servers through its configuration file.
- Pi requires its MCP adapter.

## CLI Options

Customize how MCP servers are registered.

| Option | Description |
|---|---|
| `-a, --agent` | Select a target agent. Can be repeated. |
| `--all` | Select all detected supported agents. |
| `--scope` | Choose `global` or `project` configuration. |
| `--name` | Set a custom MCP server name. |
| `--env` | Pass environment variables (`KEY=VALUE`). Can be repeated. |
| `--arg` | Pass additional execution arguments. Can be repeated. |
| `--transport` | Select `stdio`, `http`, or `sse`. |
| `--executable` | Specify the package executable or console script. |
| `-y, --yes` | Skip interactive confirmations and use detected defaults. |
| `--dry-run` | Preview configuration changes without modifying files. |
| `-v, --verbose` | Display detailed information and configuration previews. |
| `--help` | Display command help. |
| `--version` | Display the installed version. |

### Examples

**Install an MCP in multiple agents:**

```bash
uvx add-mcp package-name -a cursor -a codex
```

**Install an MCP in all detected agents:**

```bash
uvx add-mcp package-name --all
```

**Install at project level:**

```bash
uvx add-mcp package-name --scope project -a codex
```

**Use a custom server name:**

```bash
uvx add-mcp package-name --name my-server
```

**Pass environment variables:**

```bash
uvx add-mcp ./server.py --env API_KEY=example
```

**Pass additional execution arguments:**

```bash
uvx add-mcp ./server.py --arg=--verbose
```

**Combine arguments and environment variables:**

```bash
uvx add-mcp ./server.py \
  --arg=--verbose \
  --env API_KEY=example \
  --scope project \
  -a codex
```

**Preview changes before applying them:**

```bash
uvx add-mcp package-name --all --dry-run
```

**Show detailed configuration previews:**

```bash
uvx add-mcp package-name --dry-run --verbose
```

## How It Works

add-mcp handles the installation and configuration process automatically.

1. **Identifies the source:** Determines whether the MCP comes from PyPI, GitHub, a remote endpoint, or a local Python script.
2. **Detects AI agents:** Identifies supported agents installed on your system.
3. **Selects targets:** Lets you choose which agents should receive the MCP configuration.
4. **Prepares execution:** Determines the appropriate command, arguments, environment variables, and transport.
5. **Updates configuration:** Writes the MCP registration using each agent's native configuration format.

No manual configuration editing required.

## Configuration and Safety

add-mcp is designed to preserve your existing agent configurations.

- Existing MCP entries are preserved.
- Identical registrations are skipped.
- Conflicting server names require a different name.
- Global configuration is used by default.
- Project-level configuration is available for agents that support it.
- `--dry-run` lets you preview changes before applying them.

**Important considerations:**

- JSONC files are read as JSON5 and rewritten as JSON. Existing comments may be lost.
- Verbose previews can contain environment variable values. Avoid sharing their output if it contains secrets.

## Development

Clone the repository:

```bash
git clone https://github.com/neon-solutions/add-mcp.git
cd add-mcp
```

Install development dependencies:

```bash
uv sync --group dev
```

Run tests:

```bash
uv run pytest
```

Run linting:

```bash
uv run ruff check src tests
```

Build the distribution:

```bash
uv build
```

Test the generated package:

```bash
uvx --from dist/add_mcp-0.1.0-py3-none-any.whl add-mcp --version
```

## Publishing

add-mcp uses GitHub Actions and PyPI Trusted Publishing for automated releases.

To configure publishing:

1. Create a PyPI project named `add-mcp`.
2. Configure a Trusted Publisher for this GitHub repository.
3. Configure the publisher to use the `publish.yml` workflow and the `pypi` environment.
4. Update the package version in `pyproject.toml`.
5. Create a matching version tag.

The GitHub Actions workflow builds and publishes the distribution using GitHub OIDC authentication.

See the repository's publishing workflow for implementation details.

## Contributing

Contributions are welcome!

If you want to add support for a new AI agent, improve an existing adapter, or fix a bug, feel free to open an issue or submit a pull request.

Please follow the existing architecture and include tests for new functionality.

## License

See [LICENSE](LICENSE) for details.

---

**One command. Any supported agent. MCP servers configured automatically.**
