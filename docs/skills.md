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
- `skills/search-scholarly-literature/`
- `skills/build-method-matrix/`
- `skills/map-review-evidence/`
- `skills/draft-evidence-based-review/`
- `skills/audit-literature-review/`
- `skills/notion-mcp-connect/`
- `skills/spec-coding/`
- `skills/file-status-governance/`
- `skills/research-corpus-pipeline/`
- `skills/scientific-experiment-governance/`
- `skills/verified-project-reporting/`
- `skills/project-context-governance/`
- `skills/modular-project-coordination/`

`notion-mcp-connect` 负责可复用的 Notion MCP 工作流：

- 配置 hosted Notion MCP
- 通过 `codex mcp login notion` 恢复 OAuth
- 验证真实 workspace 访问，而不是只看 `enabled = true`
- 把稳定流程同步进全局与项目模板

### 程序开发与验收

直接说明要解决的问题和希望交付的结果。[spec-coding](../skills/spec-coding/SKILL.md) 会先读取已有成果，从缺少依据的环节继续。只想讨论时说“先给方案”，需要实际开发时说“实现并验证”。无需分别输入 `/plan` 和 `/goal`。

| 类型 | 典型请求 | 默认做法 |
| --- | --- | --- |
| SC-0 | 修正按钮文字或一次性小脚本 | 直接实现并聚焦验证，省去正式文档 |
| SC-1 | 新建独立工具或增加数据导入功能 | 用一份[综合规格](../skills/spec-coding/references/spec-template.md)或现有记录关联设计、验收样例和测试，按风险独审 |
| SC-2 | 更换核心算法、迁移数据或调整跨模块架构 | 复用项目计划，关键假设先验证，重要里程碑和交付前安排独审 |

[十个开发环节](../skills/spec-coding/references/development-lifecycle.md)可以合并。先明确验收依据和数据语义，按可运行的功能链逐步交付。反复出现的问题先定位共同根因，再比较局部修复、重构和重新设计。根据证据调整实现，及时简化重复逻辑。

[独立审查](../skills/spec-coding/references/independent-review.md)由未参与实现者只读核对原始需求、代码和测试。交付时逐项列出结果与证据，独审缺失、验收未通过或尚未验证的内容单独说明。只有明确的学习或结对目标才启用教学环节。

### 其他专项技能

`file-status-governance` 负责长期项目的文件版本和资料索引治理：

- 维护 `(MAIN)/(WIP)/(RVW)/(REF)/(SUP)/(ARC)/(VOID)` 生命周期
- 区分文件状态与资料证据等级
- 维护唯一的项目文件与资料总索引
- 把重命名、引用修复、索引更新和旧路径扫描放在同一轮完成

`research-corpus-pipeline` 负责文献语料端到端编排：

- 串联检索、筛选、Zotero、合法全文、文献卡、方法矩阵、证据映射、写作与审查
- 维护稳定 record ID、Zotero item key、citation key、attachment key 和本地卡片路径
- 使用小批、查重、读回和 reconciliation 约束 Zotero 写入
- 保持 Zotero 书目权威和项目本地页码证据权威之间的清晰边界

`scientific-experiment-governance` 负责正式科研计算和试验产物：

- 区分探索、正式和发布级 run
- 维护代码、配置、输入、环境、随机性、输出与验证身份
- 管理 run manifest、validation report 和 figure lineage
- 把进入报告的数值结果链接到可复现运行和科学验证证据

`verified-project-reporting` 负责事实驱动的项目报告：

- 从计划、规格、验证、run、决策记录和项目总索引取证
- 区分完成、进行中、阻塞、待决策、建议和未知
- 维护 evidence ledger、可编辑主源和发布检查门
- 为周报、阶段收口、正式报告和汇报材料提供一致状态底座

`read-pdf` 负责通用 PDF 阅读工作流：

- 快速摘要
- 定向提取
- 比较两份 PDF
- 从 PDF 提炼术语、接口和稳定结论

`pdf-literature-analysis` 负责学术论文级别的 PDF 精读与分析卡沉淀：

- 生成单篇论文的结构化 markdown 分析卡
- 提炼关键观点、方法、公式、结果和结论，并附原文摘录与页码
- 区分作者陈述、分析归纳、项目迁移判断与不确定状态
- 生成可直接进入方法矩阵的标准字段
- 按标准或详尽模式对论文参考文献做角色分类

`modular-project-coordination` 负责项目明确启用后的职责模块协作：

- 区分主协调、功能/共享支撑模块及成果任务，默认两级组织，最多三级
- 建立角色入口、文件责任、关键事件交接与消费者采用记录
- 模块约定内自主，主对话协调跨模块影响；长期结构调整由用户决定
- 逐成果指定主源负责人，并以来源证据完成整体验收

`project-context-governance` 负责项目与模块的上下文恢复：

- 按相关入口检索计划、决定和证据，保持项目与模块摘要短小
- 工作记忆指向权威记录，不形成第二份计划或验收台账
- 将稳定知识、长期边界和重复方法分别晋升到对应层

`layered-project-planning` 负责复杂、长周期、多模块或多阶段项目的分层计划工作流：

- 判断何时从单文档 plan 升级为分层计划
- 区分总计划、模块或阶段计划与执行清单，计划粒度不等于组织层级
- 分别表达职责模块、跨模块里程碑和当前执行，复用有效的阶段式计划
- 保留阶段执行快照，支持阶段复盘

模块协作的接入和技能分工见 [modular-project-workflow.md](modular-project-workflow.md)。项目声明启用后再组织模块，不因安装技能自动改造所有项目。

`search-scholarly-literature` 负责学术检索与筛选：

- 把研究问题转成中英文检索式和可复现检索协议
- 支持直接检索、外部检索结果接收和混合补搜
- 记录数据库、查询、日期、筛选决定、全文状态和证据缺口
- 不把搜索摘要当作论文结论证据

`build-method-matrix` 负责跨文献方法比较：

- 把文献卡归一化为方法矩阵和变量矩阵
- 比较模型、输入输出、假设、标定、验证、数据和计算需求
- 区分作者报告、跨文献归纳和项目适配判断
- 把缺失证据路由回检索或 PDF 分析

`map-review-evidence` 负责综述框架和论点证据映射：

- 先通过文档类型闸门区分综述、方案、计划和汇报
- 建立章节、论点、证据、反证、图表和 Gap ID 映射
- 把项目具体方案延后到专门的适配或方法归纳章节
- 冻结可供正文写作使用的提纲版本

`draft-evidence-based-review` 负责正式综述正文：

- 只从冻结提纲、证据映射、方法矩阵和文献卡起草
- 以正式研究报告语言介绍代表研究、方法结构、验证和局限
- 保持引用、公式、变量、工况和结论边界一致
- 对缺口使用显式占位，不用合理化推测补齐

`audit-literature-review` 负责独立质量审查：

- 检查范围漂移、选择偏向、论点证据错配和引文误用
- 检查方法覆盖、矛盾证据、公式变量和项目方案先行问题
- 以 findings-first 方式输出严重度、位置和回退阶段
- 审查与修改分离，除非用户明确要求直接修订

上述研究 skills 的编排方式见 [research-review-to-method-synthesis-workflow.md](research-review-to-method-synthesis-workflow.md)。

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

repo-managed skill 可以用仓库脚本检查或安装：

```powershell
python scripts/sync_global_skills.py check research-corpus-pipeline scientific-experiment-governance verified-project-reporting
python scripts/sync_global_skills.py install research-corpus-pipeline scientific-experiment-governance verified-project-reporting
py -3.12 scripts/test_workflow_skill_contracts.py
```

目标已存在且不同的情况下，脚本默认拒绝覆盖。人工审查后才使用 `--replace`；旧副本会先进入 `~/.codex/backups/skill-sync-<timestamp>/`。

## 第三方来源

如果你希望从上游目录仓库中挑选 skill 或 plugin，先看：

- [third-party-intake.md](third-party-intake.md)
- `templates/global/THIRD_PARTY_CATALOG.md`
- `templates/global/catalog/openai/`
