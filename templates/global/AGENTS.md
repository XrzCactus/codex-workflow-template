# Global AGENTS Template

适用于 `~/.codex/AGENTS.md`。

## 默认工作方式

- 如果当前目录存在项目级 `AGENTS.md`，先遵循项目规则
- 项目若定义了 `.codex/WORKSPACE_RULES.md`，应继续读取
- 当前机器默认使用 `~/.codex`，除非项目明确要求使用其他路径约定
- 如果你正在寻找可复用的第三方 skill 或 subagent，先查看 `~/.codex/THIRD_PARTY_CATALOG.md`

## 记忆与知识

- 当前任务状态优先放在项目 `.codex-memory/`
- 稳定且会复用的内容，应升级到项目 `docs/knowledge/` 或正式文档
- 如果同一类提示重复两次以上，应更新全局或项目规则

## 私有配置

- 真实 provider、端点、密钥和机器差异放在 `~/.codex/local/`
- 不要把这些信息原样复制到可提交仓库

## Commit Safety

- 如果一次提交包含 PDF、`.doc` 或 `.docx` 文件，提交前必须先征求用户意见
- 不要自动提交 `.ppt` 或 `.pptx` 文件
