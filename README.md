# Codex Bridge

[中文文档](README.zh-CN.md) · [MIT License](LICENSE)

A local MCP bridge for delegating execution from Antigravity to Codex CLI, with a read-only activity dashboard, session continuation and compact objective reports. Its MCP core is designed for future client integrations.

## Architecture

```mermaid
flowchart LR
    A[Antigravity — tested] --> M[Codex Bridge]
    B[Claude Code — planned] -.-> M
    C[Cursor — planned] -.-> M
    D[Custom Agent — planned] -.-> M
    M <--> E[Codex CLI]
    M --> F[Local Activity Dashboard]
```

**Current support:** Antigravity is the only integrated and tested client. Conversation identifiers, name and archive synchronization, and dashboard client labels are currently Antigravity-specific. Claude Code, Cursor, and custom agents are potential integrations; they are not yet supported or verified.

## Quick start

Requirements: Python 3.11+, Codex CLI installed and authenticated. Run:

```sh
python setup.py
python bridge.py --config config.json --daemon
```

Merge the generated mcp_config.json into the MCP client settings. Open http://127.0.0.1:8765. New calls may supply a stable conversation UUID as owner; pass the same owner to continue the Codex session. For Antigravity, the included rules and session_hook.py are examples of integration; install and configure a SessionStart hook to inject the conversation ID. The default is lazy tool loading and read-only execution.

## Tools

- codex_start — run or resume, optionally return immediately (wait_seconds=0)
- codex_status — compact status or detailed events
- codex_context — latest session context
- codex_list — historical jobs
- codex_cancel — terminate an active job

The daemon keeps logs locally. Do not expose the dashboard or RPC port to a network. Owner identifiers are routing keys, not authentication. This is a single-user prototype. Full-access execution is available explicitly and should be used only with trusted callers and tasks. Codex authentication is handled by the official CLI.

Run tests with python -m unittest -v. Windows has been tested; macOS/Linux have not been verified. The application uses Antigravity conversation metadata when present for display and archiving. No real user logs or credentials are distributed.
