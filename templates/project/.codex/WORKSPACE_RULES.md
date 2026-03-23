# Workspace Rules Template

## Scope

本文件定义项目级工作规则。若某个子目录存在更具体的规则文件，则子目录规则可以在其作用范围内进一步收紧。

## Read Order

推荐读取顺序：

1. 项目根 `AGENTS.md`
2. 本文件
3. `docs/knowledge/index.md`
4. `.codex-memory/README.md`

## Memory Policy

- 当前状态、任务草稿、近期决策写入本地 `.codex-memory`
- 不稳定信息不要直接写入长期知识层
- 已稳定的结论应升级到 `docs/knowledge/`

## Knowledge Policy

- `docs/knowledge/` 用于长期可复用知识
- 每条知识笔记应尽量说明来源、适用范围与当前确定性
- 若某条笔记只对单个短任务有效，不应进入知识层

## Validation

- 在结束任务前，确认是否有需要补充到知识层或规则层的稳定结论
- 如果同类约束被重复口头强调，应更新项目 `AGENTS.md` 或本文件
- 涉及 PDF、`.doc`、`.docx` 的提交，默认先暂停并征求用户确认
- `.ppt`、`.pptx` 默认不提交，除非项目有明确例外
