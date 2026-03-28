# 新项目接入指南

本指南用于把模板仓接入一个新项目。

## 目标

接入完成后，你应该能清楚区分：

- 全局规则在哪里
- 项目规则在哪里
- 本机私有配置放哪里
- 当前工作记忆放哪里
- 长期知识沉淀放哪里
- 新任务如何描述
- 复杂任务何时先写计划
- 任务收口前如何做 review

## 项目层接入步骤

1. 在项目根目录复制 `templates/project/` 中的文件与目录结构
2. 把 `templates/project/.gitignore` 合并到项目根 `.gitignore`
3. 在项目的 `docs/` 中复制以下模板文档：
   - [task-template.md](task-template.md)
   - [plan-template.md](plan-template.md)
   - [plan-hierarchy.md](plan-hierarchy.md)
   - [review-checklist.md](review-checklist.md)
4. 在本机创建项目级 `.codex/local/`
5. 根据项目实际情况修改项目根 `AGENTS.md`，但保留 `核心思维与暂停机制` 作为默认硬规则
6. 根据项目实际情况修改 `.codex/WORKSPACE_RULES.md`，并保留暂停触发条件与输出格式
7. 保留 `.codex-memory/` 骨架，但不要把真实当前状态写进版本库
8. 开始把稳定知识整理到 `docs/knowledge/`
9. 如果项目已经有中长期推进需要，创建 `docs/plans/` 并建立至少一份项目总 plan
10. 如果项目需要接入 hosted Notion MCP，保留 `.codex/config.toml` 里的 `notion` 配置，并同步 `.codex/NOTION_MCP_RECOVERY.md`

## 全局层接入

1. 复制 `templates/global/AGENTS.md` 到 `~/.codex/AGENTS.md`
2. 参考 `templates/global/config.toml` 整理全局配置
3. 如需维护全局 `agents` / `subagents`，创建 `~/.codex/agents/` 并复制 `templates/global/agents/README.md`
4. 在 `~/.codex/local/` 保存个人 provider、机器差异、私有说明
5. 如需维护第三方能力候选清单，可复制 `templates/global/THIRD_PARTY_CATALOG.md` 到 `~/.codex/THIRD_PARTY_CATALOG.md`
6. 如果启用 hosted Notion MCP，完成配置后运行 `codex mcp login notion`

## Skills 接入

1. skills 作为仓库资产保存在 `skills/`
2. 真正使用时，将目标 skill 目录复制到 `~/.codex/skills/`
3. 当前环境默认使用 `~/.codex/skills`
4. 如果参考官方文档，也可以把这理解为与你环境兼容的 `.agents/skills` 对应层
5. 本轮不自动安装 skill，也不在本机和仓库两边长期维护双份副本
6. 如果你希望标准化 Notion MCP 的连接、恢复与验收，优先使用 `skills/notion-mcp-connect/`

## 私有边界

- 真实 `config.toml` 可以比模板更复杂，但敏感项应只留在本机
- 真实 `.codex-memory` 内容默认不提交
- 真实示例不要覆盖模板仓中的脱敏示例

## 首次会话建议

新会话进入项目后，推荐按以下顺序建立上下文：

1. 全局 `AGENTS.md`
2. 项目根 `AGENTS.md`
3. `.codex/WORKSPACE_RULES.md`
4. `docs/task-template.md`
5. `docs/plan-template.md`
6. `docs/plan-hierarchy.md`
7. `docs/review-checklist.md`
8. `docs/knowledge/index.md`
9. `.codex-memory/README.md`

如果项目或全局安装了自定义 `agent` / `subagent`，它们也应默认继承对应层级 `AGENTS.md` 中的 `核心思维与暂停机制`，而不是绕过这些入口规则。
