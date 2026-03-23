# Plan Template

这份模板只用于复杂任务，不要求每个小任务都写。

如果你已经确定需要写 plan，但还不确定它该放在项目文档还是工作记忆里，继续看 [plan-hierarchy.md](plan-hierarchy.md)。

## 默认触发条件

- 多文件修改
- 架构或目录调整
- 长期任务
- 需求仍然模糊
- 需要先对齐成功标准

## 模板

```md
# Plan

## Problem

- 当前要解决的核心问题是什么

## Goal

- 最终要达成什么状态

## Known Context

- 当前已经确认的事实、规则、入口文件、相关目录

## Unknowns

- 还不确定但会影响方案的点

## Approach

- 准备采取的实现路径、步骤和顺序

## Acceptance

- 完成后如何判断这次方案是成功的

## Risks

- 可能导致返工、冲突或失败的主要风险
```

## 使用提醒

- `Problem` 解释现状，不提前写解法
- `Unknowns` 只保留真正影响方案的疑点
- `Approach` 强调顺序和边界
- `Acceptance` 要能回到任务目标
- `Risks` 优先写高影响项
