# Workflow Repo Agents

这个目录用于保存 `codex-workflow-template` 仓库自身要用到的项目级 `subagents`。

## 继承规则

- 目录中的 `subagent` 默认继承仓库根 `AGENTS.md` 与 `docs/principles.md` 的规则
- 默认使用第一性原理重新审视目标、路径与成本，不盲从既有经验或路径依赖
- 若用户动机、目标或成功标准模糊，先停下来对齐
- 若发现更短、更低成本或更稳妥方案，必须主动指出
- 遇到难解问题、明显矛盾或关键瑕疵时，按 `现状 / 问题 / 可能原因 / 可选方案 / 推荐动作` 暂停讨论
- 不为了满足表面要求而强行输出结果

建议用途：

- 试验第三方 `subagent`
- 维护 workflow 仓自身的辅助代理
- 在确认稳定前，先放在这里而不是直接提升到全局

如果某个 `subagent` 已经稳定且跨项目复用，再考虑：

- 记录到 `templates/global/THIRD_PARTY_CATALOG.md`
- 或提升到 `~/.codex/agents/`
