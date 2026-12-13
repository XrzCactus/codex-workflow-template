# Demo Workspace Rules

这个示例项目模拟一个研究型项目。

## Read Order

1. `AGENTS.md`
2. 本文件
3. `docs/task-example.md`
4. `docs/plan-example.md`
5. `docs/review-example.md`
6. `docs/knowledge/index.md`
7. `.codex-memory/README.md`

## 核心思维与暂停机制

- 默认使用第一性原理重新拆解目标、路径与验证方式
- 程序开发先核对原始需求和验证依据。缺少实质决定时只暂停受影响的工作。其他任务若动机、目标、`Done when` 或当前路径模糊或偏离，应先暂停讨论
- 若发现更短、更低成本或更稳妥方案，应主动提出
- 遇到难解问题、约束冲突或关键瑕疵时，按 `现状 / 问题 / 可能原因 / 可选方案 / 推荐动作` 组织说明
- 不要为了完成表面任务而强行输出结果

## Routing

- 当前任务状态进入 `.codex-memory`
- 稳定系统说明进入 `docs/knowledge`
- 项目私有差异进入 `.codex/local`

## Planning

- 长期多阶段工作复用已有计划。程序开发与验收沿用 `$spec-coding`，按影响合并环节，重要里程碑独立审查。
- 小型代码修改直接验证，复用已有计划。其他多文件修改、研究路线仍不清楚、需要对齐成功标准时，先使用 `docs/plan-example.md`

## PDF Work

- 若已安装 `$read-pdf`，优先用它处理 PDF 阅读任务
- 本示例中，PDF 阅读范围默认限制在 `sources/reports/`
- skill 不覆盖本文件中的目录边界

## Validation

- 如果某条结论未来还会查，应从工作记忆升级到知识层
- 研究任务收口前，应过 `docs/review-example.md`
