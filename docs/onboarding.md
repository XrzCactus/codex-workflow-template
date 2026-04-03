# 新项目接入指北

本指北用于把模板仓接入一个新项目。

## 目标

接入完成后，你应能清楚区分：

- 全局规则放哪里
- 项目规则放哪里
- 本机私有配置放哪里
- 当前工作记忆放哪里
- 长期知识沉淀放哪里
- 新任务如何描述
- 复杂任务何时先写计划
- 现成能力应该从哪里开始检索

## 项目层接入步骤

1. 在项目根目录复制 `templates/project/` 中的文件与目录结构
2. 把 `templates/project/.gitignore` 合并到项目根 `.gitignore`
3. 在项目的 `docs/` 中复制以下模板文档：
   - [task-template.md](task-template.md)
   - [plan-template.md](plan-template.md)
   - [plan-hierarchy.md](plan-hierarchy.md)
   - [review-checklist.md](review-checklist.md)
4. 在本机创建项目级 `.codex/local/`
5. 根据项目实际情况修改项目根 `AGENTS.md`
6. 根据项目实际情况修改 `.codex/WORKSPACE_RULES.md`
7. 保留 `.codex-memory/` 骨架，但不要把真实当前状态写进版本库
8. 开始把稳定知识整理到 `docs/knowledge/`
9. 如果项目已有中长期推进需要，创建 `docs/plans/` 并建立至少一份项目总 plan
10. 如果项目需要接入 hosted Notion MCP，保留 `.codex/config.toml` 里的 `notion` 配置，并同步 `.codex/NOTION_MCP_RECOVERY.md`

## 全局层接入步骤

1. 复制 `templates/global/AGENTS.md` 到 `~/.codex/AGENTS.md`
2. 参考 `templates/global/config.toml` 整理全局配置
3. 复制 `templates/global/THIRD_PARTY_CATALOG.md` 到 `~/.codex/THIRD_PARTY_CATALOG.md`
4. 复制 `templates/global/catalog/openai/` 到 `~/.codex/catalog/openai/`
5. 如需维护全局 `agents` / `skills`，创建 `~/.codex/agents/` 与 `~/.codex/skills/`
6. 在 `~/.codex/local/` 保存个人 provider、机器差异与私有说明
7. 如启用 hosted Notion MCP，完成配置后运行 `codex mcp login notion`

## 第三方能力接入顺序

遇到“这件事可能已经有现成能力”时，优先按下面顺序查：

1. `~/.codex/catalog/openai/plugins/INDEX.md`
2. `~/.codex/catalog/openai/skills/INDEX.md`
3. 本地缓存源码
4. 上游仓库

默认判断规则：

- 平台集成类需求先查 plugin
- 任务型能力先查 skill
- plugin 若出现 `app unavailable`，先验证底层能力是否已能工作

## Skills 接入

1. skills 作为仓库资产保存在 `skills/`
2. 真正使用时，将目标 skill 目录复制到 `~/.codex/skills/`
3. 当前环境默认使用 `~/.codex/skills`
4. 如果参考官方文档，也可把这理解为与 `.agents/skills` 对应的一层
5. 如需标准化 Notion MCP 的连接、恢复与验收，优先使用 `skills/notion-mcp-connect/`

## 私有边界

- 真实 `config.toml` 可以比模板更复杂，但敏感项只留在本机
- 真实 `.codex-memory` 内容默认不提交
- 真实示例不要覆盖模板仓中的脱敏示例

## 首次会话建议

新会话进入项目后，建议按以下顺序建立上下文：

1. 全局 `AGENTS.md`
2. 项目根 `AGENTS.md`
3. `.codex/WORKSPACE_RULES.md`
4. `docs/task-template.md`
5. `docs/plan-template.md`
6. `docs/plan-hierarchy.md`
7. `docs/review-checklist.md`
8. `docs/knowledge/index.md`
9. `.codex-memory/README.md`
