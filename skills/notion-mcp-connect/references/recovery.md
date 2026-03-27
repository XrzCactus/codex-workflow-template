# Notion MCP Recovery Reference

## Stable Hosted Configuration

Use the official hosted Notion MCP:

```toml
[mcp_servers.notion]
url = "https://mcp.notion.com/mcp"
enabled = true
```

This hosted server uses OAuth. Do not add a manual bearer token for it.

## Fast Recovery Path

Run:

```powershell
codex mcp login notion
```

If the current UI still looks stale, reload the window or start a new Codex session.

## Symptom Guide

### `Auth required`

- Meaning: OAuth is missing or stale.
- Action: run `codex mcp login notion`.

### `invalid_grant` or invalid refresh token

- Meaning: a previously stored OAuth token expired or was revoked.
- Action: re-run `codex mcp login notion`.

### `notion` is enabled, but Codex still cannot read Notion

- Meaning: config exists, but auth is not usable in the current session.
- Action: clear the stale auth state in the MCP UI if available, then run `codex mcp login notion` again and reload the window.

### transport error or startup timeout while calling Notion tools

- Meaning: the hosted server was discovered, but the current session failed during startup or request transport.
- Action: retry in a fresh session first. If it repeats, re-run `codex mcp login notion`, then reload the window.

## Verification Ladder

Use stronger checks in this order:

1. `codex mcp list`
2. A fresh Codex session can list Notion MCP resources
3. A fresh Codex session can call a minimal workspace tool such as `notion_get_users(user_id="self")`
4. A fresh Codex session can search for a known page or database title

Treat steps 3 and 4 as the real proof of workspace access.

## Promotion Targets

When syncing this workflow into reusable assets, update these files:

- `templates/global/config.toml`
- `templates/project/.codex/config.toml`
- `templates/project/.codex/NOTION_MCP_RECOVERY.md`
- `examples/demo-project/.codex/config.toml`
- `examples/demo-project/.codex/NOTION_MCP_RECOVERY.md`

If the workflow becomes a durable reusable capability, keep the canonical procedure in `skills/notion-mcp-connect/`.
