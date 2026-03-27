# Notion MCP Workflow

This document captures the reusable workflow for connecting Codex to the hosted Notion MCP, recovering OAuth, and verifying that workspace access is actually working.

Related document:

- `docs/notion-mcp-promotion.md`: why this workflow is promoted into global config, project templates, and a reusable skill

## Canonical Skill

- Repo skill: `skills/notion-mcp-connect/`
- Suggested global install path: `~/.codex/skills/notion-mcp-connect/`

## Canonical Hosted Config

```toml
[mcp_servers.notion]
url = "https://mcp.notion.com/mcp"
enabled = true
```

The hosted server uses OAuth. Do not add a manual bearer token for it.

## Recovery

Run:

```powershell
codex mcp login notion
```

If the current Codex UI still looks stale, reload the window or start a new session.

If fresh sessions fail with a transport error or startup timeout, retry once in a new session first, then re-run `codex mcp login notion`.

## Verification

Use a real Notion tool call or a search for a known page or database title. Do not treat `enabled = true` or visible MCP resources as sufficient proof by themselves.

## Template Sync Targets

- `templates/global/config.toml`
- `templates/project/.codex/config.toml`
- `templates/project/.codex/NOTION_MCP_RECOVERY.md`
- `examples/demo-project/.codex/config.toml`
- `examples/demo-project/.codex/NOTION_MCP_RECOVERY.md`
