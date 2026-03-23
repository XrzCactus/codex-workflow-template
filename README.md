# Codex Workflow Template

这个仓库用于沉淀一套可复用的 Codex 个人工作流模板。

它吸收两类实践：

- OpenAI 官方建议的 `AGENTS.md`、`config.toml`、skills 与项目分层方法
- `codex-memory-lite` 的结构化记忆思路，但将真实工作记忆与长期知识沉淀拆开

## 仓库目标

- 给未来的新项目提供稳定接入模板
- 明确区分全局层、项目层、本机私有层、工作记忆层、长期知识层
- 让模板、说明、示例可以进入 GitHub，而真实私有配置和真实项目记忆默认不公开

## 目录概览

- `docs/`：原则、架构、接入、维护、隐私边界
- `templates/`：全局模板、项目模板、记忆骨架、知识骨架、忽略规则
- `examples/demo-project/`：一个脱敏示例项目
- `AGENTS.md`：维护这个模板仓本身的规则

## 当前默认约定

- 当前机器优先使用 `~/.codex` 作为全局目录
- 官方文档有时会提到 `~/.agents` 或 `.agents/skills`
- 本仓库会说明两种路径，但模板与示例默认兼容当前 `.codex` 现实

## 使用顺序

1. 先阅读 `docs/architecture.md`
2. 再按 `docs/onboarding.md` 接入一个新项目
3. 根据 `docs/privacy.md` 设置公开边界
4. 按 `docs/maintenance.md` 维护规则与模板

## 首版非目标

- 不做自动化
- 不默认公开真实项目记忆
- 不内置自定义 skills 成品
- 不要求第一次接入就完成深度知识建模

