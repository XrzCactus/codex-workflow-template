# Skills Guide

本仓库把 skill 视为“已经稳定、值得复用的流程封装”。

## 当前策略

- repo 自带的稳定 skills 保存在 `skills/`
- 真正使用时，再按需要安装到本机 `~/.codex/skills/`
- 不要求在模板仓库和本机长期维护双份同名副本
- 官方 OpenAI skills / plugins 通过 `templates/global/catalog/openai/` 做统一检索

## 路径约定

- 当前环境默认路径：`~/.codex/skills`
- 官方文档有时会提到：`~/.agents/skills`
- 在这套 workflow 中，以 `~/.codex/skills` 作为实际落地路径

## 何时把流程升级为 skill

- 你反复给出同一类 prompt
- 你反复修正同一类工作流
- 这套流程已经足够稳定，不想每次从头解释

## 当前 repo-managed skills

- `skills/read-pdf/`
- `skills/pdf-literature-analysis/`
- `skills/layered-project-planning/`
- `skills/notion-mcp-connect/`

`notion-mcp-connect` 负责可复用的 Notion MCP 工作流：

- 配置 hosted Notion MCP
- 通过 `codex mcp login notion` 恢复 OAuth
- 验证真实 workspace 访问，而不是只看 `enabled = true`
- 把稳定流程同步进全局与项目模板

`read-pdf` 负责通用 PDF 阅读工作流：

- 快速摘要
- 定向提取
- 比较两份 PDF
- 从 PDF 提炼术语、接口和稳定结论

`pdf-literature-analysis` 负责学术论文级别的 PDF 精读与分析卡沉淀：

- 生成单篇论文的结构化 markdown 分析卡
- 提炼关键观点、方法、结果和结论，并附原文摘录与页码
- 对论文全部参考文献做角色分类
- 把分析结果沉淀为可复用综述材料

`layered-project-planning` 负责复杂、长周期、多阶段项目的分层计划工作流：

- 判断何时从单文档 plan 升级为分层计划
- 建立 L1 总计划、L2 阶段计划、L3 阶段 todo 结构
- 约束当前阶段与后续阶段的书写粒度
- 保留阶段执行快照，支持阶段复盘

## 官方 OpenAI 能力的使用方式

当任务明显涉及“现成能力检索”时，优先先查：

1. `templates/global/catalog/openai/plugins/INDEX.md`
2. `templates/global/catalog/openai/skills/INDEX.md`
3. 对应本地缓存源码

判断规则：

- 平台连接、OAuth、MCP、connector 类需求，优先 plugin
- 任务方法论、文档处理、研究分析、开发辅助类需求，优先 skill
- plugin 装不上时，优先验证底层能力，而不是先卡在安装 UI

## 安装建议

1. 复制目标 skill 目录到 `~/.codex/skills/`
2. 确认目录下存在 `SKILL.md`
3. 若技能来自 OpenAI 官方目录，先在索引里记录其推荐使用条件
4. 进入项目后，继续服从项目自己的 `AGENTS.md` 与 `.codex/WORKSPACE_RULES.md`

## 第三方来源

如果你希望从上游目录仓库中挑选 skill 或 plugin，先看：

- [third-party-intake.md](third-party-intake.md)
- `templates/global/THIRD_PARTY_CATALOG.md`
- `templates/global/catalog/openai/`
