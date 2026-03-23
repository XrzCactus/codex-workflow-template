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

## Routing

- 当前任务状态进入 `.codex-memory`
- 稳定系统说明进入 `docs/knowledge`
- 项目私有差异进入 `.codex/local`

## Planning

- 多文件修改、研究路线仍不清楚、需要对齐成功标准时，先使用 `docs/plan-example.md`

## PDF Work

- 若已安装 `$read-pdf`，优先用它处理 PDF 阅读任务
- 本示例中，PDF 阅读范围默认限制在 `sources/reports/`
- skill 不覆盖本文件中的目录边界

## Validation

- 如果某条结论未来还会查，应从工作记忆升级到知识层
- 研究任务收口前，应过 `docs/review-example.md`

