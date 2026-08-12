# Project Codex Entry

本文件只保留项目特有边界和 Source of Truth。通用开发、规划与文件治理流程由全局规则和 skills 提供。

## Read Order

1. `.codex/WORKSPACE_RULES.md`（若存在）
2. `docs/knowledge/index.md`（若存在）
3. `.codex-memory/README.md`（若存在；只读取当前任务相关链接）
4. 当前任务对应的 plan、spec、实现和测试

## Source Of Truth

- 项目目标与完成标准：`{path}`
- 当前计划：`{path}`
- 领域知识入口：`{path}`
- 数据与接口契约：`{path}`
- 验证入口：`{command or path}`

## Project Boundaries

- `{runtime, dependency, license, data, unit, confidentiality, or external-system boundary}`
- `{paths or artifacts that must not be edited or committed}`
- `{project-specific failure and compatibility rules}`

## Workflow Routes

- 高风险代码改动使用 `$spec-coding`。
- 多阶段长期工作使用 `$layered-project-planning`。
- 文档版本和资料总索引治理使用 `$file-status-governance`。
- 长期文献语料、Zotero、证据卡和引用闭环使用 `$research-corpus-pipeline`。
- 进入比较、报告或决策的科研计算使用 `$scientific-experiment-governance`。
- 周报、阶段总结和发布报告使用 `$verified-project-reporting`，并以项目事实源为依据。

## Verification

- `{focused test/lint/type/format commands}`
- `{acceptance evidence and output locations}`

## Commit Boundaries

- `{project-specific commit, large-file, binary, or generated-output rules}`
