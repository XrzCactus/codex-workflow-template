---
name: notion-mcp-connect
description: Connect, recover, and verify the official hosted Notion MCP for Codex. Use when a user wants to connect Codex to Notion, when `notion` MCP is enabled but access still fails, when Codex shows `Auth required` or `invalid_grant`, or when a stable Notion MCP setup should be promoted into global config, project config, or workflow templates.
---

# Notion MCP Connect

Use this skill to set up or repair the official hosted Notion MCP for Codex.

Check project `AGENTS.md` and `.codex/WORKSPACE_RULES.md` first if the task also changes project templates or verification scope.

This skill assumes the hosted server at `https://mcp.notion.com/mcp` and OAuth login. Do not use a manual bearer token for this hosted server.

## Quick Start

1. Put the hosted server in either `~/.codex/config.toml` or project `.codex/config.toml`:

```toml
[mcp_servers.notion]
url = "https://mcp.notion.com/mcp"
enabled = true
```

2. Run:

```powershell
codex mcp login notion
```

3. Complete the browser OAuth flow.
4. If the current Codex UI still looks stale, reload the window or start a new session.

## Recovery Workflow

When Notion access fails:

1. Distinguish config from auth. `enabled = true` only means the server is turned on.
2. Re-run `codex mcp login notion`.
3. If the MCP UI still shows stale auth, disconnect or clear auth for `notion`, then run login again.
4. Reload the Codex window if the current session does not pick up the new auth state.
5. If fresh Codex sessions fail with a transport error or startup timeout, retry in a new session first, then re-run login and reload the window.
6. Do not fill a manual bearer token for the hosted Notion MCP unless the user is using a different self-managed server.

## Verification

Prefer a verification that proves workspace access, not just server discovery:

- `codex mcp list` should show `notion` enabled with OAuth.
- Ask a fresh Codex session to call a minimal Notion action such as `notion_get_users(user_id="self")` or to search for a known page or database title.
- Treat "resources are visible" as weaker evidence than a successful workspace tool call.

## Workflow Promotion

When promoting this setup into reusable assets:

- Put the safe hosted-server snippet into `templates/global/config.toml` when you want machine-level availability.
- Keep the same snippet in `templates/project/.codex/config.toml` when project templates should stay self-contained.
- Add or update `.codex/NOTION_MCP_RECOVERY.md` in project templates when future work is likely to depend on Notion.
- Keep the repeatable procedure in this skill, and keep template docs short and stable.

## Reference

Read [recovery.md](references/recovery.md) when you need exact symptoms, recovery decisions, verification checks, or template sync targets.
