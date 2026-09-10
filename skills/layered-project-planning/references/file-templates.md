# File Templates

Use these sections as a menu. Merge them into an existing plan when separate files would duplicate the same state.

If a module map or project-wide artifact index already owns a table below, link to that record instead of maintaining a second copy. The master plan owns project milestones; module plans own their execution details and link acceptance evidence.

## Project Master Plan

```md
# <项目名> 总计划

## 项目目标与范围

- 目标：<最终结果>
- 范围：<边界>

## 模块责任表

| 模块ID | 类型 | 责任边界 | 负责人 | 主要成果 | 当前里程碑 | 依赖 | 计划入口 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `M1` | `功能/共享支撑/成果交付` | `<范围>` | `<负责人>` | `<成果>` | `<状态>` | `<依赖>` | `<链接或本文件章节>` |

## 项目级里程碑

| 里程碑 | 达成条件 | 涉及模块 | 状态 | 证据 |
| --- | --- | --- | --- | --- |
| `<名称>` | `<条件>` | `M1, M2` | `planned/active/blocked/completed` | `<路径或ID>` |

## 成果登记

| 成果ID | 成果 | 负责人 | 贡献模块 | 验收条件 | 状态 | 权威文件/证据 |
| --- | --- | --- | --- | --- | --- | --- |
| `D1` | `<成果>` | `<负责人>` | `M1, M2` | `<条件>` | `<状态>` | `<路径或ID>` |

## 跨模块依赖与接口

| 事项 | 发起模块 | 受影响模块 | 协调结论 | 状态 | 记录 |
| --- | --- | --- | --- | --- | --- |
| `<事项>` | `M1` | `M2` | `<结论或待决策>` | `<状态>` | `<链接>` |

## 治理规则

- 模块在已授权范围与验收条件内自主推进
- 跨模块变化在项目级协调并同步受影响计划
- 长期模块增删合并由用户确认，既有工作的任务拆解自主完成
- 共享工作区中文件同一时刻只有一个维护负责人
```

## Module Plan

```md
# <模块名> 模块计划

## 责任与边界

- 负责人：<负责人>
- In：<负责范围>
- Out：<明确不负责>
- 所有文件或接口：<路径/接口>

## 成果与验收

| 成果ID | 输出 | 验收条件 | 当前里程碑 | 证据 |
| --- | --- | --- | --- | --- |
| `D1` | `<输出>` | `<条件>` | `<状态>` | `<路径或ID>` |

## 依赖与接口

- 上游：<模块、输入、版本>
- 下游：<模块、输出、接口>
- 需项目级协调：<事项或无>

## 执行入口

- 当前清单：<链接或本文件章节>
- 最近检查点：<链接>
```

## Execution Checklist

```md
# <模块或成果> 执行清单

## Now

- [ ] <动作>
  - 负责人：<负责人>
  - 预期输出：<输出>
  - 前置依赖：<依赖或无>

## Next

- [ ] <动作>

## Blocked

- [ ] <动作> — 阻塞：<原因与解除条件>

## Done

- [x] <动作> — 证据：<路径或ID>
```

Keep completed checklists and milestone reviews as historical snapshots. An older stage-based `plan.md`/`todo.md` directory may continue unchanged; link it from the current project or module plan when it remains relevant.
