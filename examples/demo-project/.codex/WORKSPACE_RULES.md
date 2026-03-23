# Demo Workspace Rules

这个示例项目模拟一个研究型项目。

## Read Order

1. `AGENTS.md`
2. 本文件
3. `docs/knowledge/index.md`
4. `.codex-memory/README.md`

## Routing

- 当前任务状态进入 `.codex-memory`
- 稳定系统说明进入 `docs/knowledge`
- 项目私有差异进入 `.codex/local`

## Validation

- 如果某条结论未来还会查，应从工作记忆升级到知识层

