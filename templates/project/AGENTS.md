# Project AGENTS Template

新会话进入项目后，优先读取以下文件：

1. `.codex/WORKSPACE_RULES.md`
2. `docs/task-template.md`
3. `docs/plan-template.md`
4. `docs/review-checklist.md`
5. `docs/knowledge/index.md`
6. `.codex-memory/README.md`

## 使用原则

- `AGENTS.md` 只保留入口式规则和高频硬约束
- 详细工作规则继续写在 `.codex/WORKSPACE_RULES.md`
- 当前与近期工作状态写入本地 `.codex-memory`
- 稳定可复用知识升级到 `docs/knowledge/`

## 核心思维与暂停机制

- 默认用第一性原理重新审视目标、路径和成本，不盲从既有经验或表面需求
- 不默认假设需求方已经完全想清目标；若动机、目标或 `Done when` 模糊，先暂停对齐
- 若发现更短、更低成本或更稳妥的方案，应主动说明取舍
- 遇到难解问题、明显矛盾或关键瑕疵时，先停下来讨论，不要为了交付表面结果而强行输出
- 详细暂停触发条件与输出格式，继续看 `.codex/WORKSPACE_RULES.md`

## 任务与计划

- 每次正式任务默认先按任务模板描述
- 多文件修改、架构调整、长期任务、需求不清时，先按计划模板整理方案
- 普通小任务可以直接执行，但仍建议把 `Done when` 说清楚

## Review

- 任务收口前，必须过对应的 review 清单
- 代码任务优先看测试、校验和回归风险
- 研究任务优先看来源追踪、事实与推断区分、知识升级

## PDF 工作

- 如果本机已安装 `$read-pdf`，优先用它处理 PDF 阅读、提取、总结和比较任务
- skill 不覆盖项目规则；项目限定的 PDF 范围、源文档边界和输出要求优先级更高

## 版本控制边界

- 任何删除文件或目录、覆盖性移动、批量清理、`Remove-Item`、`git reset`、`git restore`、`git checkout --` 等破坏性操作，必须先征求用户明确许可
- `.codex/local/` 为项目私有覆盖目录
- `.codex-memory/` 只提交骨架与索引
- 真实当前状态、活跃任务正文、归档正文默认不提交
- 如果一次提交包含 PDF、`.doc` 或 `.docx` 文件，提交前必须先征求用户意见
- 不要自动提交 `.ppt` 或 `.pptx` 文件
