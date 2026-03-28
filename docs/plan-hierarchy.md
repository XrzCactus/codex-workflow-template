# Plan Hierarchy

这份文档用于说明不同层级的 plan 应该放在哪里、保留多久，以及何时从 `memory` 升级成正式计划文档。

它解决的问题不是“如何写 plan”，而是“plan 写完后放哪一层最合适”。

## 核心原则

- 长期、稳定、跨会话复用的计划，进入项目正式文档
- 短期、执行中、强上下文依赖的计划，进入 `.codex-memory/`
- `plan-template.md` 负责统一计划结构
- 本文负责说明计划层级和存放位置

## 推荐层级

| 层级 | 典型内容 | 推荐位置 | 是否纳入 Git | 适用时长 |
| --- | --- | --- | --- | --- |
| 项目总 plan | 项目阶段目标、里程碑、主路径、优先级 | `docs/plans/project-master-plan.md` | 是 | 周到月 |
| 子项目 / 主题 plan | 某个系统、模块、专题方向的中程路线 | `docs/plans/<topic>.md` | 是 | 天到周 |
| 长任务 plan | 跨多个会话、需要反复回看的复杂任务方案 | `docs/plans/tasks/<task>.md` 或先在 `.codex-memory/`，成熟后升级 | 视情况 | 天到周 |
| 会话级执行计划 | 当前会话做到哪、下一步干什么、临时拆解 | `.codex-memory/current.md` 或 `.codex-memory/tasks/<task>.md` | 默认不提交正文 | 小时到天 |

## 默认分工

可以把计划管理记成一句话：

`长期路线放 docs/plans，执行现场放 .codex-memory。`

更具体地说：

- 会影响项目方向、阶段划分、里程碑安排的 plan，不应只放在 memory
- 只为当前这轮执行服务、很快就会失效的 plan，不必上升为正式项目文档
- 同一个复杂任务如果跨了多个会话，通常应从临时 plan 升级为可回看的任务 plan

## 什么时候用项目级正式计划

以下情况，建议把 plan 写进 `docs/plans/`：

- 它会跨多个会话持续推进
- 它会影响项目优先级、排期或阶段目标
- 你以后需要回看“为什么这样安排”
- 它不只是当前一次操作的拆解，而是未来还会沿用的路线

## 什么时候只放在 Memory

以下情况，优先放在 `.codex-memory/`：

- 只是本次任务的临时拆解
- 依赖当前会话上下文，脱离现场就不成立
- 很可能今天或这两天内就会失效
- 主要目的是让下一轮继续工作时无缝衔接

## 推荐目录约定

不是每个项目一开始都必须建立完整计划目录。

但只要项目已经出现中长期推进需要，建议采用：

```text
docs/
  plans/
    project-master-plan.md
    hybrid-powertrain.md
    tasks/
      extract-pdf-knowledge.md
.codex-memory/
  current.md
  tasks/
    extract-pdf-knowledge.md
```

如果某个 initiative 已经明显进入“多阶段、可复盘、需要阶段清单独立”的状态，可进一步在 `docs/plans/` 下为它建立分层计划目录：

```text
docs/
  plans/
    <initiative>/
      plan.md
      01_阶段名/
        plan.md
        todo.md
      02_阶段名/
        plan.md
        todo.md
```

这种结构下：

- `<initiative>/plan.md` 负责 L1 总体阶段计划
- 每个阶段目录的 `plan.md` 负责 L2 阶段计划
- 每个阶段目录的 `todo.md` 负责 L3 执行清单

如果需要这种工作流，优先使用 `skills/layered-project-planning/`，而不是临时发明第二套目录规则。

## 和其他文档的关系

- [task-template.md](task-template.md)：定义任务输入
- [plan-template.md](plan-template.md)：定义复杂任务的计划结构
- [routing-decision-table.md](routing-decision-table.md)：定义 `memory / knowledge / rule / skill` 分流
- `docs/plans/`：保存长期计划
- `.codex-memory/`：保存执行现场

## 从临时 Plan 升级到正式 Plan 的触发条件

一份原本只存在于 `.codex-memory/` 的 plan，出现以下情况时，建议升级：

- 已经跨越多个会话
- 任务变成了一个阶段性工作包
- 后续还会由你或其他协作者反复回看
- 计划本身已经比执行细节更稳定

## 任务收口时怎么处理 Plan

任务结束前，可以按这个顺序判断：

1. 这份 plan 是否已经失效，只需留在工作记忆里
2. 这份 plan 是否还会持续推进，应升级到 `docs/plans/`
3. 这份 plan 中是否已经产出了稳定知识，应升级到 `docs/knowledge/`
4. 这份 plan 是否暴露出长期规则，应更新 `AGENTS.md` 或 `.codex/WORKSPACE_RULES.md`

## V1 默认策略

当前 v1 不强制每个项目都预建 `docs/plans/`。

默认策略是：

- 小项目或短任务：plan 可以主要在 `.codex-memory/` 中运行
- 一旦出现跨会话、跨阶段、跨主题推进，再建立 `docs/plans/`
- 不把所有层级的 plan 都堆进一个文件
- 也不把整个项目的主计划只留在 memory
