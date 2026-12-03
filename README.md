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

## Prerequisites

Complete these steps before installing the bridge:

| Requirement | Setup / verification |
| --- | --- |
| Antigravity desktop app | Install from [Google Antigravity](https://antigravity.google/) and sign in with your Google account. Confirm a normal conversation works. |
| Python 3.11+ | Install Python and make it available in your terminal. Check `python --version`. No additional Python packages are required. |
| Node.js and npm | Required if installing Codex CLI through npm. Verify with `node --version` and `npm --version`. |
| Codex CLI | Install with `npm install -g @openai/codex` if it is not already installed. Verify `codex --version`. |
| Codex authentication | Run `codex login`, complete the ChatGPT sign-in (or use your configured API authentication), then check `codex login status`. A working Codex account with available usage is required. |
| Git (optional) | Needed only to clone the repository; downloading the source ZIP also works. |

The bridge uses the authentication already configured in Codex CLI; it does not require a separate API key in its configuration. Antigravity and Codex must both be able to reach their respective services.

## Quick start

Clone the repository (or download and extract its source ZIP), then run:

```sh
git clone https://github.com/DWJ0905/codex-bridge.git
cd codex-bridge
python setup.py
python bridge.py --config config.json --daemon
```

Merge the generated `mcp_config.json` entry into Antigravity's MCP settings (preserve other servers). Keep the daemon running and open <http://127.0.0.1:8765/>. Restart Antigravity to reload the MCP configuration. New calls may supply a stable conversation UUID as `owner`; pass the same owner to continue the Codex session. The included rules and `session_hook.py` are integration examples; configure a SessionStart hook to inject the conversation ID. The default is lazy tool loading and read-only execution.

For the first smoke test, ask Antigravity to use Codex Bridge to reply `bridge-ok`, and check that the result appears on the dashboard. If the server cannot connect, check that the daemon is running, both apps are signed in, and the generated executable and script paths are correct.

## Tools

- codex_start — run or resume, optionally return immediately (wait_seconds=0)
- codex_status — compact status or detailed events
- codex_context — latest session context
- codex_list — historical jobs
- codex_cancel — terminate an active job

The daemon keeps logs locally. Do not expose the dashboard or RPC port to a network. Owner identifiers are routing keys, not authentication. This is a single-user prototype. Full-access execution is available explicitly and should be used only with trusted callers and tasks. Codex authentication is handled by the official CLI.

Run tests with python -m unittest -v. Windows has been tested; macOS/Linux have not been verified. The application uses Antigravity conversation metadata when present for display and archiving. No real user logs or credentials are distributed.
