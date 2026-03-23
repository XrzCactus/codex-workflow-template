# Workspace Rules Template

## Scope

本文件定义项目级工作规则。若某个子目录存在更具体的规则文件，则子目录规则可以在其作用范围内进一步收紧。

## Read Order

推荐读取顺序：

1. 项目根 `AGENTS.md`
2. 本文件
3. `docs/task-template.md`
4. `docs/plan-template.md`
5. `docs/review-checklist.md`
6. `docs/knowledge/index.md`
7. `.codex-memory/README.md`

## Task Intake

- 默认使用任务模板描述任务输入
- 至少说明 `Goal / Context / Constraints / Done when / Artifacts`
- 如果任务输入缺少关键约束，应先补清楚，再执行

## Planning

以下场景默认先写计划：

- 多文件修改
- 架构或目录调整
- 长期任务
- 需求仍然模糊
- 需要先澄清成功标准

## Memory Policy

- 当前状态、任务草稿、近期决策写入本地 `.codex-memory`
- 不稳定信息不要直接写入长期知识层
- 已稳定的结论应升级到 `docs/knowledge/`

## Knowledge Policy

- `docs/knowledge/` 用于长期可复用知识
- 每条知识笔记应尽量说明来源、适用范围与当前确定性
- 若某条笔记只对单个短任务有效，不应进入知识层

## Review Policy

- 任务收口前，必须过对应的 review 清单
- 代码任务重点检查测试、校验、回归与 diff 风险
- 研究任务重点检查来源追踪、事实与推断区分、知识升级

## PDF Work

- 若本机已安装 `$read-pdf`，优先使用它处理 PDF 阅读、提取和总结任务
- 使用 skill 前，先检查项目或子目录是否限定 PDF 可读范围
- 项目或子目录对 PDF 范围、源文档和输出结构的要求，优先级高于 skill

## Validation

- 在结束任务前，确认是否有需要补充到知识层或规则层的稳定结论
- 如果同类约束被重复口头强调，应更新项目 `AGENTS.md` 或本文件
- 涉及 PDF、`.doc`、`.docx` 的提交，默认先暂停并征求用户确认
- `.ppt`、`.pptx` 默认不提交，除非项目有明确例外

