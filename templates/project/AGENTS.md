# Project AGENTS Template

新会话进入项目后，优先读取以下文件：

1. `.codex/WORKSPACE_RULES.md`
2. `docs/knowledge/index.md`
3. `.codex-memory/README.md`

## 使用原则

- `AGENTS.md` 只保留入口式规则和高频硬约束
- 详细工作规则继续写在 `.codex/WORKSPACE_RULES.md`
- 当前与近期工作状态写入本地 `.codex-memory`
- 稳定可复用知识升级到 `docs/knowledge/`

## 版本控制边界

- `.codex/local/` 为项目私有覆盖目录
- `.codex-memory/` 只提交骨架与索引
- 真实当前状态、活跃任务正文、归档正文默认不提交
- 如果一次提交包含 PDF、`.doc` 或 `.docx` 文件，提交前必须先征求用户意见
- 不要自动提交 `.ppt` 或 `.pptx` 文件
