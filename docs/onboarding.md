# 新项目接入指南

本指南用于把模板仓接入一个新项目。

## 目标

接入完成后，你应该能清楚区分：

- 全局规则在哪里
- 项目规则在哪里
- 本机私有配置放哪里
- 当前工作记忆放哪里
- 长期知识沉淀放哪里

## 步骤

1. 在项目根目录复制 `templates/project/` 中的文件与目录结构
2. 把 `templates/project/.gitignore` 合并到项目根 `.gitignore`
3. 在本机创建项目级 `.codex/local/`
4. 根据项目实际情况修改项目根 `AGENTS.md`
5. 根据项目实际情况修改 `.codex/WORKSPACE_RULES.md`
6. 保留 `.codex-memory/` 骨架，但不要把真实当前状态写进版本库
7. 开始把稳定知识整理到 `docs/knowledge/`

## 全局层接入

1. 复制 `templates/global/AGENTS.md` 到 `~/.codex/AGENTS.md`
2. 参考 `templates/global/config.toml` 整理全局配置
3. 在 `~/.codex/local/` 保存个人 provider、机器差异、私有说明

## 私有边界

- 真实 `config.toml` 可以比模板更复杂，但敏感项应只留在本机
- 真实 `.codex-memory` 内容默认不提交
- 真实示例不要覆盖模板仓中的脱敏示例

## 首次会话建议

新会话进入项目后，推荐按以下顺序建立上下文：

1. 全局 `AGENTS.md`
2. 项目根 `AGENTS.md`
3. `.codex/WORKSPACE_RULES.md`
4. `docs/knowledge/index.md`
5. `.codex-memory/README.md`

