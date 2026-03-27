# Notion MCP Recovery

## Current Setup

- Codex config uses the official hosted Notion MCP:
  - `https://mcp.notion.com/mcp`
- This connection uses OAuth.
- Do not rely on a manual bearer token for this hosted server.

## Important Rule

- `enabled = true` only means the MCP server is turned on.
- It does not guarantee that OAuth is still valid.
- The bearer token field in the MCP UI does not need to be filled for the hosted Notion MCP.

## Recommended Stable Config

Use the following in `config.toml`:

```toml
[mcp_servers.notion]
url = "https://mcp.notion.com/mcp"
enabled = true
```

## Fastest Recovery Method

If Notion becomes unreadable again, run:

```powershell
codex mcp login notion
```

This is the preferred recovery path.

## If It Still Fails

1. Open Codex MCP settings in VS Code.
2. Find `notion`.
3. Disconnect, clear auth, or remove the stale session if that option is present.
4. Run again:

```powershell
codex mcp login notion
```

5. If needed, reload VS Code:

```text
Ctrl+Shift+P -> Developer: Reload Window
```

## Symptom Guide

### Symptom: `Auth required`

- Meaning: OAuth is missing or the current session has not reconnected.
- Action: run `codex mcp login notion`.

### Symptom: `invalid_grant` or invalid refresh token

- Meaning: a previously stored OAuth refresh token has expired or been revoked.
- Action: re-run `codex mcp login notion`.

### Symptom: VS Code shows Notion is enabled, but Codex still cannot read Notion

- Meaning: MCP is enabled, but auth is not valid.
- Action: re-run `codex mcp login notion`.

### Symptom: transport error or startup timeout while calling Notion tools

- Meaning: the hosted server was discovered, but the current session failed during startup or request transport.
- Action: retry in a fresh session first. If it repeats, re-run `codex mcp login notion`, then reload the window.

## What Not To Do

- Do not manually fill `MCP_BEARER_TOKEN` for the hosted Notion MCP.
- Do not treat the enable switch as proof that the connection is authenticated.

## Verification

After re-login, verify by asking Codex to read a known Notion page or list a known Notion page or database title.
