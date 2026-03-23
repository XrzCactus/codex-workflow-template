# Workflow Repo Agents

这个目录用于保存 `codex-workflow-template` 仓库自身要用到的项目级 `subagents`。

建议用途：

- 试验第三方 `subagent`
- 维护 workflow 仓自身的辅助代理
- 在确认稳定前，先放在这里而不是直接提升到全局

如果某个 `subagent` 已经稳定且跨项目复用，再考虑：

- 记录到 `templates/global/THIRD_PARTY_CATALOG.md`
- 或提升到 `~/.codex/agents/`
