# 工作原则

## 任务描述

向 Codex 发起任务时，至少说清四件事：

- 目标
- 上下文
- 约束
- 完成标准

## 规则沉淀

- 反复出现的长期规则，应进入 `AGENTS.md` 或 `.codex/WORKSPACE_RULES.md`
- 只在当前任务有用的信息，应留在 `.codex-memory`
- 已经稳定、未来还会查的知识，应升级到 `docs/knowledge/`

## 文档职责

- `AGENTS.md`：短、硬、入口式规则
- `.codex/WORKSPACE_RULES.md`：项目级详细工作规则
- `.codex-memory/`：当前与近期工作记忆
- `docs/knowledge/`：长期可复用知识

## 完成标准

任务完成前，至少应确认：

- 结果是否满足目标
- 是否违反约束
- 是否有需要补进知识层的稳定结论
- 是否有需要更新规则的重复摩擦点

