# Notion MCP 连接与恢复流程升级说明

## 背景

- 这条流程来自多个项目里反复出现的 Notion 接入、失效恢复与验收需求。
- 实际问题不只是写入 `mcp_servers.notion` 配置，还包括 OAuth 失效、当前会话未刷新，以及 fresh session 下的 transport error 或 startup timeout。

## 它解决的问题

- 避免每次从头解释 hosted Notion MCP 的接入方法。
- 区分“已启用 MCP”和“已确认可访问 Notion 工作区”。
- 给全局配置、项目模板、恢复文档和 skill 提供一致的落点。

## 适用场景

- 用户要求把 Notion 接入提升为默认做法或长期规则。
- 新项目需要复用同一套 hosted Notion MCP 配置。
- Codex 出现 `Auth required`、`invalid_grant`、transport error 或 startup timeout。
- 需要把这套做法同步到 workflow 仓。

## 不适用场景

- 使用自建 MCP 服务，而不是 `https://mcp.notion.com/mcp`。
- 需要手工 bearer token 的非 hosted 服务。
- 只做一次性、短期的临时接入，不打算长期复用。

## 建议沉淀位置

- 组合方案：`全局设置 + skill + workflow 模板`

原因：

- 全局设置负责默认可发现的 MCP 入口。
- `skill` 负责连接、恢复、验收流程。
- workflow 模板负责把配置和恢复文档带到未来项目。

## 建议触发条件

- 用户表达“以后默认这样做”“升级为全局/长期规则”“同步到 workflow”。
- 新项目复制模板后需要接入 Notion。
- 当前会话或 fresh session 对 Notion 工具调用失败。

## 建议默认行为

- 先产出结构化升级说明稿。
- 再判断应落在 `全局设置`、`skill`、`workflow 模板`，还是组合方案。
- 未经用户明确确认，不直接修改全局和 workflow 仓。
- 未经用户明确要求，不创建或委派其它 agent。

## 建议目录与文件结构

- 全局配置模板：`templates/global/config.toml`
- 项目配置模板：`templates/project/.codex/config.toml`
- 项目恢复文档模板：`templates/project/.codex/NOTION_MCP_RECOVERY.md`
- 示例项目恢复文档：`examples/demo-project/.codex/NOTION_MCP_RECOVERY.md`
- 工作流说明：`docs/notion-mcp.md`
- 可复用 skill：`skills/notion-mcp-connect/`

## 与现有工作方式的兼容关系

- 兼容当前仓库的 `AGENTS.md -> docs -> templates -> skills` 分层。
- 不把真实 token、真实项目状态写进仓库。
- 项目级规则继续高于 skill。
- 这条流程本质上是稳定工作法，落在 `docs/`、`templates/`、`skills/` 是合理的。

## 实施边界

- 不自动提交与 Notion 无关的工作区改动。
- 不自动推送 GitHub。
- 不自动创建其它 agent。
- 不把 bearer token 写进模板仓。

## 其它 Agent 处理建议

- 当前不建议默认拆给其它 agent。

原因：

- 这类工作先要判断规则落点，再决定实施边界。
- 规则判断和仓库内落点设计耦合较高，不适合先外包再回收。
- 如果以后用户明确要求委派，更适合拆分文档同步或 skill 验证这类边车任务，而不是把规则判断本身交出去。

## 验收标准

- 用户提出“升级为长期规则”时，agent 会先给出说明稿，再执行改动。
- 仓库里存在统一的 hosted Notion MCP 配置、恢复文档、skill 与说明文档。
- `README.md`、`docs/architecture.md`、`docs/onboarding.md` 的入口关系保持一致。
- `skills/notion-mcp-connect/` 通过结构校验。
- 运行时已知问题被明确记录，而不是被隐去。
