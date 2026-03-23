# 工作原则

## 任务输入

向 Codex 发起任务时，默认使用固定任务模板：

- `Goal`
- `Context`
- `Constraints`
- `Done when`
- `Artifacts / Source of Truth`

对应模板见 [task-template.md](task-template.md)。

## 何时必须先写计划

以下场景默认先写计划，再动手：

- 多文件修改
- 架构或目录调整
- 长期任务
- 用户需求仍然模糊
- 任何需要先澄清成功标准的任务

对应模板见 [plan-template.md](plan-template.md)。

如果要判断不同层级的 plan 该放在哪里，继续看 [plan-hierarchy.md](plan-hierarchy.md)。

## 规则沉淀

- 反复出现的长期规则，应进入 `AGENTS.md` 或 `.codex/WORKSPACE_RULES.md`
- 只在当前任务有用的信息，应留在 `.codex-memory`
- 已经稳定、未来还会查的知识，应升级到 `docs/knowledge/`
- 反复出现的稳定工作流，应先文档化，再考虑做成 skill

如果不确定该分流到哪里，先看 [routing-decision-table.md](routing-decision-table.md)。

## 文档职责

- `AGENTS.md`：短、硬、入口式规则
- `.codex/WORKSPACE_RULES.md`：项目级详细工作规则
- `.codex-memory/`：当前与近期工作记忆
- `docs/knowledge/`：长期可复用知识
- `docs/review-checklist.md`：任务收口前的双轨检查
- `skills/`：已经稳定、值得复用的流程

## 验证与 review

任务完成前，至少应确认：

- 结果是否满足目标
- 是否违反约束
- 是否有需要补进知识层的稳定结论
- 是否有需要更新规则的重复摩擦点
- 是否已经过对应的 review 清单

对应清单见 [review-checklist.md](review-checklist.md)。

## 提交安全

- 如果一次提交包含 PDF、`.doc` 或 `.docx` 文件，应先征求用户意见
- 未经用户明确同意，不自动提交这类文档
- `.ppt`、`.pptx` 默认不提交
