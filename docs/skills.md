# Skills Guide

本仓库把 skill 视为“已经稳定、值得复用的流程封装”。

## 当前策略

- skill 作为仓库资产，保存在 `skills/`
- 真正使用时，再安装到本机 `~/.codex/skills/`
- 当前仓库不自动安装 skill
- 当前仓库也不要求在本机和模板仓里长期维护双份副本
- 对第三方来源的 skill，建议先登记到全局候选清单，再决定是否试装

## 路径约定

- 当前环境默认路径：`~/.codex/skills`
- 官方文档有时会提到：`~/.agents/skills`
- 在这套 workflow 中，以 `~/.codex/skills` 为实际落地路径

## 何时把流程升级为 skill

- 你反复给出同一类 prompt
- 你反复修正同一类工作流
- 这套流程已经足够稳定，不想每次从头解释

## 当前 skills

- `skills/read-pdf/`
- `skills/pdf-literature-analysis/`
- `skills/layered-project-planning/`
- `skills/notion-mcp-connect/`

`notion-mcp-connect` handles the reusable Notion MCP workflow:
- configure the hosted Notion MCP
- recover OAuth with `codex mcp login notion`
- verify real workspace access instead of only checking `enabled = true`
- sync the stable flow into global and project templates

`read-pdf` 只负责通用 PDF 阅读流程：

- 快速摘要
- 定向提取
- 比较两份 PDF
- 从 PDF 提炼术语、接口和稳定结论

`pdf-literature-analysis` 负责学术论文级别的 PDF 精读与分析卡沉淀：

- 生成单篇论文的结构化 markdown 分析卡
- 提炼关键观点、方法、结果和结论，并在每条下方附原文摘录与页码
- 对论文全部参考文献做角色分类
- 把论文分析结果沉淀为可复用的综述写作材料
- 不替代 `read-pdf`，而是用于更严格、更可追溯的文献分析工作

`layered-project-planning` 负责复杂、长周期、多阶段项目的分层计划工作流：

- 判断何时该从单文件 plan 升级为分层计划
- 建立 L1 总计划、L2 阶段计划、L3 阶段 todo 的结构
- 约束当前阶段与后续阶段的书写粒度
- 保留阶段执行快照，支持阶段复盘
- 与 Notion、知识库、工作文档等外部系统协同，但不在本地复制整份正文

项目级范围限制、目录边界、来源要求，仍然优先服从项目自己的 `AGENTS.md` 和 `.codex/WORKSPACE_RULES.md`。

## 安装建议

1. 复制 skill 目录到 `~/.codex/skills/`
2. 确认该目录下存在 `SKILL.md`
3. 如果 skill 带 `agents/openai.yaml`，一起保留
4. 进入项目时，按项目规则决定是否调用 skill

## 第三方来源

如果你希望从上游目录型仓库中挑选 skill 或 subagent，建议先查看：

- [third-party-intake.md](third-party-intake.md)
- `templates/global/THIRD_PARTY_CATALOG.md`
