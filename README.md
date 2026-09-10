# Codex Workflow Template

这个仓库用于沉淀一套可复用的 Codex 个人工作流模板。
它吸收两类实践：

- OpenAI 官方建议的 `AGENTS.md`、`config.toml`、`skills`、`plugins` 与项目分层方法
- 本机当前已经验证过的 `.codex` 工作流约定，包括 memory / knowledge / 第三方能力索引方式

## 仓库目标

- 给未来的新项目提供稳定接入模板
- 明确区分全局层、项目层、本机私有层、工作记忆层、长期知识层
- 让模板、说明、示例可以进入 GitHub，而真实私有配置和真实项目记忆默认不公开

## 目录概览

- `docs/`：原则、架构、接入、维护、隐私边界、任务模板、计划模板、plan 分层、review 清单、规则升级模板、skills 说明、第三方能力接入规则、文件状态与资料索引治理、手动检索归纳工作流、研究综述到方法方案归纳工作流
- `templates/`：全局模板、项目模板、全局 `agents` 目录说明、`catalog/openai/` 能力索引、记忆骨架、知识骨架、忽略规则
- `.codex/`：本仓维护自身 workflow 时使用的配置
- `skills/`：repo-managed skills，包含 PDF 阅读与文献分析、研究语料编排、分层计划、学术检索、方法矩阵、证据映射、综述写作与审查、规格开发、科研试验治理、事实驱动报告和 Notion 连接能力
- `scripts/`：可验证地检查或安装 repo-managed skills 的维护脚本，并包含跨 skill 契约回归测试
- `examples/demo-project/`：一个脱敏示例项目
- `AGENTS.md`：维护这个模板仓库本身的规则

## 推荐阅读顺序

1. [docs/architecture.md](docs/architecture.md)
2. [docs/principles.md](docs/principles.md)
3. [docs/routing-decision-table.md](docs/routing-decision-table.md)
4. [docs/plan-hierarchy.md](docs/plan-hierarchy.md)
5. [docs/task-template.md](docs/task-template.md)
6. [docs/plan-template.md](docs/plan-template.md)
7. [docs/review-checklist.md](docs/review-checklist.md)
8. [docs/rule-promotion-template.md](docs/rule-promotion-template.md)
9. [docs/skills.md](docs/skills.md)
10. [docs/notion-mcp.md](docs/notion-mcp.md)
11. [docs/third-party-intake.md](docs/third-party-intake.md)
12. [docs/manual-search-synthesis-workflow.md](docs/manual-search-synthesis-workflow.md)
13. [docs/research-review-to-method-synthesis-workflow.md](docs/research-review-to-method-synthesis-workflow.md)
14. [docs/file-status-and-material-index-governance.md](docs/file-status-and-material-index-governance.md)
15. [docs/onboarding.md](docs/onboarding.md)
16. [docs/modular-project-workflow.md](docs/modular-project-workflow.md)：按职责模块组织对话、计划、工作记忆与成果

## 当前默认约定

- 当前机器优先使用 `~/.codex` 作为全局目录
- 官方文档有时会提到 `~/.agents` 或 `.agents/skills`
- 本仓库会说明两种路径，但模板与示例默认兼容当前 `.codex` 现实

## 当前工作流主线

1. 用任务模板说明 `Goal / Context / Constraints / Done when / Artifacts`
2. 默认用第一性原理校准目标、动机、路径与成本；若目标或路径明显有问题，先暂停讨论
3. 遇到复杂任务时，先写计划，再执行
4. 在项目中把当前状态写入 `.codex-memory/`
5. 把稳定结论升级到 `docs/knowledge/`
6. 任务收口前，按对应 review 清单检查
7. 对反复出现的稳定流程，再提升为 skill
8. 对“可能已有现成能力”的任务，先查 `templates/global/THIRD_PARTY_CATALOG.md` 与 `templates/global/catalog/openai/`
9. 对“我手动搜、你负责归纳”的研究任务，按 `docs/manual-search-synthesis-workflow.md` 交接材料
10. 对需要从文献检索推进到综述和方法方案的长期研究，按 `docs/research-review-to-method-synthesis-workflow.md` 分阶段调用专用 skills
11. 对存在多版本报告和复杂资料的项目，按 `docs/file-status-and-material-index-governance.md` 维护状态前缀和统一登记表
12. 对文献到写作闭环调用 `research-corpus-pipeline`，对正式科研结果调用 `scientific-experiment-governance`，对周报和阶段报告调用 `verified-project-reporting`
13. 项目明确启用模块协作时，调用 `modular-project-coordination`；采用项目与模块两级职责、关键事件同步及逐成果负责，具体见 [模块协作工作流](docs/modular-project-workflow.md) 与 [脱敏示例](examples/modular-project/README.md)

## 首版非目标

- 不做自动化提交
- 不默认公开真实项目记忆
- 不把 skill 或 plugin 自动安装到本机
- 不要求第一次接入就完成深度知识建模
