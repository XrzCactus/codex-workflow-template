# Third-Party Catalog

适用于 `~/.codex/THIRD_PARTY_CATALOG.md`。

这个文件用于维护当前机器优先采用的第三方能力入口，并把“上游来源”“本地缓存”“检索入口”“安装决策”统一到一套结构里。

## 当前主入口

当前默认优先使用 OpenAI 官方两套仓库：

- `openai/skills`
  - 上游：`https://github.com/openai/skills/tree/main`
  - 本地缓存：`vendor_imports/skills`
  - 主要承载可直接触发的 `skills`

- `openai/plugins`
  - 上游：`https://github.com/openai/plugins/tree/main`
  - 本地缓存：`.tmp/plugins`
  - 主要承载 `plugins`、插件内 `skills`、`.app.json`、`.mcp.json` 等集成能力

## 本地检索目录

以后遇到“这件事可能已经有现成能力”时，优先按下面顺序检索：

1. `catalog/openai/plugins/INDEX.md`
   - 先看是否存在更完整的插件级工作流
   - 适合带连接器、App、MCP、命令集、成套工作流的场景

2. `catalog/openai/skills/INDEX.md`
   - 再看是否存在更轻量的 skill
   - 适合单点任务能力、文档处理、开发辅助、部署辅助等场景

3. 对应本地缓存源码
   - `vendor_imports/skills/skills/.curated`
   - `.tmp/plugins/plugins`

## 选型规则

- 优先 `plugin`
  - 当需求明显是“平台集成能力”而不是单个工作流
  - 例如邮箱、日历、Notion、Slack、Figma、GitHub、Vercel 这类需要 App / MCP / 认证支持的场景

- 优先 `skill`
  - 当需求主要是“执行某类任务的方法论和工具链”
  - 例如 PDF、DOCX、调试、部署、代码审查、安全分析、文档研究

- 优先项目级，再考虑全局
  - 先判断能力是否只服务当前项目
  - 只有稳定、复用频率高、跨项目通用时才提升为全局默认

- 插件不可用时，回退到 skill / MCP
  - 某些 plugin 依赖 app surface，可能出现 `app unavailable`
  - 如果底层 MCP 或 skill 已可用，应优先继续工作，不要被插件安装弹窗卡住

## 当前目录约定

- 根入口：`THIRD_PARTY_CATALOG.md`
- OpenAI 总索引：`catalog/openai/README.md`
- Skills 索引：`catalog/openai/skills/INDEX.md`
- Plugins 索引：`catalog/openai/plugins/INDEX.md`

## 科研文献工具链

- Zotero Desktop 是本机正式文献元数据、集合、附件、item key 与 citation key 的权威系统；项目目录只保留跨系统 ID、筛选决定、全文证据和生成的引用产物。
- Better BibTeX 作为 Zotero 插件使用，不把它包装成第二套项目级文献数据库。
  - 上游发布：`https://github.com/retorquere/zotero-better-bibtex/releases`
  - 官方安装说明：`https://retorque.re/zotero-better-bibtex/installation/`
  - 安装前核对 Zotero 兼容范围、发布来源和 SHA-256；通过 Zotero 插件界面安装并重启后，再验证 citation key 与手工导出。
  - 自动导出只在手工导出、引用键审计和项目路径确认通过后启用。
- 去重插件只能提供候选；正式合并继续通过 Zotero 的重复条目流程，并在写操作后读回集合、附件与 citation key。
- 未能证明授权来源、版本身份和完整性的下载器或附件，不进入正式全文获取链。
- 已验证的机器版本、插件状态和待办放在 `~/.codex/local/`，不复制回可提交模板。

## 后续维护规则

- 新增第三方来源时，先补充到这里的“上游来源”和“检索顺序”
- 不直接把整个上游仓库内容抄进根入口，只维护检索入口和选型规则
- 具体条目放到对应的 `catalog/.../INDEX.md`
- 如果某个能力已经稳定可用，记录“推荐安装层级”和“优先使用条件”
