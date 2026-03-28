# 工作原则

## 核心思维与暂停机制

- 默认使用第一性原理重新审视目标、约束、路径、成本与验证方式，不盲从经验主义、路径依赖或“以前一直这么做”
- 不默认假设任务发起人已经完全想清目标；若动机、目标、成功标准之间存在模糊或偏离，应先停下来对齐
- 如果发现更短、更低成本或更稳妥的办法，应主动指出并说明取舍，而不是机械执行原路径
- 任何需要靠“先做出来再说”才能掩盖风险的情况，都不应被当作正常推进方式

## 何时必须停下来讨论

- 目标、动机、`Done when` 或验证方式仍然模糊
- 当前路径明显次优，但尚未和需求方对齐是否切换
- 执行过程中遇到难以解决的问题、约束冲突、事实矛盾或关键瑕疵
- 继续推进会导致结果不可靠，或者只能靠强行解释才能说成“已完成”

## 暂停时的默认输出

暂停不是只说“做不了”，而是默认按以下结构说明：

1. `现状`
2. `问题`
3. `可能原因`
4. `可选方案`
5. `推荐动作`

这样可以把“为什么停”“停在哪里”“接下来怎么选”一次说清楚，而不是把矛盾隐藏在表面结果里。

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

如果当前讨论已经进入“这条做法以后也要默认这样做”或“这条规则应该沉淀成长期资产”的范围，先用 [rule-promotion-template.md](rule-promotion-template.md) 产出结构化说明稿，再决定是否修改全局设置、skill、subagent 或 workflow。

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
- 是否在目标、路径或动机偏离时及时暂停并对齐
- 是否违反约束
- 是否有需要补进知识层的稳定结论
- 是否有需要更新规则的重复摩擦点
- 是否已经过对应的 review 清单

对应清单见 [review-checklist.md](review-checklist.md)。

## 提交安全

- 如果一次提交包含 PDF、`.doc` 或 `.docx` 文件，应先征求用户意见
- 未经用户明确同意，不自动提交这类文档
- `.ppt`、`.pptx` 默认不提交
