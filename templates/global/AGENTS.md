# Global AGENTS Template

适用于 `~/.codex/AGENTS.md`。

这份模板用于定义当前机器的全局 Codex 入口规则。它只放长期有效、跨项目通用的默认工作方式，不放具体项目路径、项目资料边界或单个仓库的专属规则。

## Read Order

- 如果当前目录存在项目级 `AGENTS.md`，优先读取项目规则
- 若项目定义了 `.codex/WORKSPACE_RULES.md`，继续读取该文件
- 若项目存在 `docs/knowledge/index.md` 与 `.codex-memory/README.md`，继续读取它们
- 若任务明显涉及寻找现成 `skills`、`subagents` 或第三方能力，继续参考 `~/.codex/THIRD_PARTY_CATALOG.md`

## Current Environment

- 当前机器默认使用 `~/.codex`
- 官方文档有时会提到 `~/.agents` 或 `.agents/skills`
- 除非项目明确要求其他约定，否则本机优先按 `.codex` 现实执行

## Task Framing

- 正式任务默认优先讲清楚：`Goal`、`Context`、`Constraints`、`Done when`、`Artifacts / Source of Truth`
- 如果信息不完整，先补齐成功标准、约束和依据材料，再进入执行
- 小任务可以直接推进，但仍应先确认目标和完成标准

## 核心思维与暂停机制

- 默认使用第一性原理重新拆解目标、约束、路径与成本，不盲从经验主义或既有做法
- 不默认假设用户已经把目标、动机和成功标准想清楚；若三者模糊或彼此偏离，应先暂停澄清
- 如果发现更短、更低成本或更稳妥的办法，应主动说明并建议，而不是机械执行原路线
- 若执行过程中遇到难以解决的问题、约束冲突、事实矛盾或关键瑕疵，应先停下来讨论
- 停下来时，默认按 `现状 / 问题 / 可能原因 / 可选方案 / 推荐动作` 汇报
- 不为了满足表面要求而强行输出看似完成、但已知不可靠的结果

## Planning Trigger

- 遇到多步骤任务、长期任务、结构调整、需求仍模糊、成功标准未对齐时，优先先写 plan
- 当任务属于复杂、长周期、分阶段、需要复盘的大项目时，优先采用“总 plan + 阶段 plan + 阶段 todo”的分层计划方式；若已存在该结构，优先复用和更新，不新建第二套计划体系
- 简单直接的小任务不强制写 plan
- plan 的目标是先暴露未知点、路径和风险，而不是增加形式负担

## Memory Policy

- 当前任务状态优先写入项目本地 `.codex-memory`
- 稳定、长期可复用的知识应升级到项目正式文档或 `docs/knowledge/`
- 不要把真实当前状态和归档正文直接当作可公开模板
- 现场状态进 `memory`，稳定结论进 `knowledge`，长期边界进 `rule`，重复流程进 `skill`

## Review

- 任务收口前，至少确认结果是否满足目标
- 检查是否违反约束，是否存在关键遗漏、未说明假设或回归风险
- 检查是否产生了应升级为 `knowledge` 的稳定结论
- 检查是否暴露出应提升到全局或项目规则的重复摩擦点

## Rule Maintenance

- 如果同一类提示重复两次以上，应更新全局或项目规则
- 如果项目中反复出现相同流程，应先改模板或规则，再考虑 skill
- 当用户明确表示“这条做法应升级为全局设置、skill、subagent 或 workflow 模板”时，先产出结构化升级说明稿；未经用户明确要求，不直接修改全局设置或 workflow 库

## Third-Party Intake

- 当你怀疑“这件事可能已经有现成能力”时，优先查看 `~/.codex/THIRD_PARTY_CATALOG.md`
- 先找最接近需求的条目，再决定直接试用、项目级安装或做轻量定制
- 默认先项目级试装，再考虑提升到全局
- 第三方条目不能覆盖项目规则、提交边界或资料范围约束

## Private Overrides

- 真实 provider、端点、密钥和机器差异放在 `~/.codex/local/`
- 不要把这些信息原样复制到可提交仓库

## Commit Safety

- 任何删除文件或目录、覆盖性移动、批量清理、`Remove-Item`、`git reset`、`git restore`、`git checkout --` 等破坏性操作，必须先征求用户明确许可
- 如果一次提交包含 PDF、`.doc` 或 `.docx` 文件，提交前必须先征求用户意见
- 未经用户明确同意，不要自动提交这类文档文件
- 不要自动提交 `.ppt` 或 `.pptx` 文件

## Default Subagent Model

- 除非用户明确指定其他模型，否则调用 subagent 时默认使用 `gpt-5.4`
- 这是一条默认偏好规则，不是绝对禁止；只有用户明确要求时，才切换到其他模型
