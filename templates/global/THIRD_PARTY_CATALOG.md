# Third-Party Catalog

适用于 `~/.codex/THIRD_PARTY_CATALOG.md`。

这个文件用于保存你常用的第三方 `skills` 和 `subagents` 候选清单。

默认用途：

- 当你觉得“这件事可能已经有现成能力”时，先查这里
- 先找接近需求的条目
- 再决定直接试用、项目级安装，或在其基础上做轻量定制

## 上游来源

- `VoltAgent/awesome-agent-skills`
- `VoltAgent/awesome-codex-subagents`

建议只把你真正可能会用到的条目放进这里，而不是全量抄录上游仓库。

## 状态说明

- `candidate`：已登记，待试用
- `trial`：已试装，正在评估
- `approved-global`：适合全局安装
- `approved-project`：更适合项目级安装
- `hold`：先保留观察
- `avoid`：当前不建议采用

## Skills Shortlist

| 名称 | 来源 | 适用场景 | 推荐安装 | 状态 | 备注 |
| --- | --- | --- | --- | --- | --- |
| `openai/pdf` | `awesome-agent-skills` | 保留版式阅读 PDF、审阅 PDF、结构化提取 | `project` | `candidate` | 和你现有 `read-pdf` 可对照评估 |
| `anthropics/pdf` | `awesome-agent-skills` | PDF 文本提取、表单与文档处理 | `project` | `candidate` | 先确认是否会与你的项目 PDF 规则冲突 |
| `openai/doc` | `awesome-agent-skills` | `.docx` 阅读、创建、编辑 | `project` | `candidate` | 适合你的 Word 工作流，但提交仍需人工确认 |
| `anthropics/docx` | `awesome-agent-skills` | Word 文档阅读与编辑 | `project` | `candidate` | 可与 `openai/doc` 二选一试用 |
| `openai/spreadsheet` | `awesome-agent-skills` | 表格分析、公式、可视化 | `project` | `candidate` | 适合后续数据表或参数表分析 |
| `anthropics/xlsx` | `awesome-agent-skills` | Excel 表格读写与分析 | `project` | `candidate` | 可作为表格工作备选 |
| `openai/notion-knowledge-capture` | `awesome-agent-skills` | 把对话转为结构化知识条目 | `global` | `hold` | 你已有 Notion / knowledge 思路，后续可评估 |
| `openai/notion-research-documentation` | `awesome-agent-skills` | 从 Notion 研究并汇总结构化结论 | `global` | `hold` | 更适合将来 Notion 成为主知识源时采用 |
| `anthropics/skill-creator` | `awesome-agent-skills` | 新建或改造 skill | `global` | `approved-global` | 你当前已经在实际使用这一类能力 |
| `anthropics/pptx` | `awesome-agent-skills` | PowerPoint 阅读与编辑 | `project` | `avoid` | 你当前规则是不自动提交 PPT/PPTX |

## Subagent Shortlist

| 名称 | 来源 | 适用场景 | 推荐安装 | 状态 | 备注 |
| --- | --- | --- | --- | --- | --- |
| `docs-researcher` | `awesome-codex-subagents` | 基于文档核验 API、规则、框架信息 | `global` | `candidate` | 适合研究型、文档型任务 |
| `search-specialist` | `awesome-codex-subagents` | 高强度检索与信息定位 | `global` | `candidate` | 适合广泛找资料或证据 |
| `knowledge-synthesizer` | `awesome-codex-subagents` | 汇总多来源信息为结构化知识 | `global` | `candidate` | 很适合你的 knowledge 沉淀方向 |
| `reviewer` | `awesome-codex-subagents` | correctness / security / regressions review | `global` | `candidate` | 适合代码类收口 |
| `code-mapper` | `awesome-codex-subagents` | 梳理代码路径与边界 | `project` | `hold` | 更适合代码仓而不是纯文档仓 |
| `agent-installer` | `awesome-codex-subagents` | 帮助浏览和安装 agent | `global` | `hold` | 方便，但先保留人工审查 |
| `browser-debugger` | `awesome-codex-subagents` | 浏览器复现与调试 | `project` | `hold` | 适合前端项目，不是当前主需求 |
| `architect-reviewer` | `awesome-codex-subagents` | 架构评审 | `project` | `hold` | 将来代码项目中更有价值 |

## 当前推荐试点顺序

建议先从以下 5 个开始：

1. `openai/pdf`
2. `openai/doc`
3. `docs-researcher`
4. `search-specialist`
5. `knowledge-synthesizer`

## 使用原则

- 默认先查这个清单，再决定是否上游检索
- 优先选“最接近需求”的条目，而不是追求最全
- 先项目级试装，再考虑提升到全局
- 如果某个条目与你的提交边界冲突，应继续遵守你自己的规则，而不是服从第三方默认行为
