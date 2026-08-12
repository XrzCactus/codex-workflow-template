# <研究主题>综述总计划

## 一句话目标

- <基于可追溯文献证据形成研究现状综述，并在审查通过后归纳项目方法方案>

## 文档类型

- 当前主文档：`研究现状综述`
- 后续派生文档：`方法方案归纳报告`

## 当前阶段

- 阶段 ID：`00`
- 阶段名称：`问题与边界`
- 阶段状态：`active`

## 阶段总表

| ID | 阶段 | Required skill | 主要产物 | 完成条件 | 状态 |
| --- | --- | --- | --- | --- | --- |
| `00` | 问题与边界 | `layered-project-planning` | 研究问题、范围、计划 | Goal、边界、Done when 明确 | `active` |
| `01` | 检索与筛选 | `search-scholarly-literature` | 检索协议、日志、筛选表 | 过程可复现，覆盖缺口明确 | `planned` |
| `02` | 语料入库 | Zotero/项目文献库能力 | 去重语料、附件状态 | 核心全文可定位 | `planned` |
| `03` | 文献卡 | `pdf-literature-analysis` | 单篇证据卡 | 核心结论可追溯 | `planned` |
| `04` | 方法矩阵 | `build-method-matrix` | 方法与变量矩阵 | 可比较字段完成 | `planned` |
| `05` | 框架映射 | `map-review-evidence` | 提纲和证据映射 | 核心论点均有证据或 Gap ID | `planned` |
| `06` | 正文写作 | `draft-evidence-based-review` | 综述正文 | 章节达到 `ready-for-audit` | `planned` |
| `07` | 独立审查 | `audit-literature-review` | 审查报告 | P0/P1 关闭 | `planned` |
| `08` | 方法归纳 | `map-review-evidence` + `draft-evidence-based-review` | 项目方法报告 | 项目判断与研究证据分离 | `planned` |

## Source Of Truth

- 检索范围：`<path>`
- 文献目录/Zotero 集合：`<collection or path>`
- 文献卡：`<path>`
- 方法矩阵：`<path>`
- 证据映射：`<path>`
- 正式报告：`<path>`

## 治理规则

- 当前阶段写实，后续阶段保留可执行骨架。
- 每个阶段使用 `stage-plan-template.md` 和 `stage-todo-template.md` 实例化。
- 发现证据缺口时按工作流返回上游，不用推测补齐。
- 研究现状综述通过审查后，再进入方法方案归纳。
- 外部同步失败不改变本地 source of truth。
