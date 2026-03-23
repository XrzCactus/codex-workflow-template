# 架构说明

这套工作流分成四层。

## 1. 全局层

全局层位于用户目录，当前默认实现路径为 `~/.codex`。

职责：

- 保存个人长期默认规则
- 保存机器级 `config.toml`
- 保存不会进入项目仓库的本机私有覆盖

推荐文件：

- `~/.codex/AGENTS.md`
- `~/.codex/config.toml`
- `~/.codex/local/`

说明：

- 官方文档有时会使用 `~/.agents` 的说法
- 当前模板默认兼容本机已经在使用的 `~/.codex`

## 2. 项目层

项目层位于项目根目录。

职责：

- 定义项目入口规则
- 定义项目级 `.codex` 配置与工作区规则
- 明确该项目的知识沉淀路径与工作记忆路径

推荐文件：

- `AGENTS.md`
- `.codex/config.toml`
- `.codex/WORKSPACE_RULES.md`
- `.codex/local/`

## 3. 工作记忆层

工作记忆层位于 `.codex-memory/`，只承载当前任务与短中期上下文。

职责：

- 记录当前状态
- 维护稳定规则索引
- 维护活跃任务索引
- 存放需要追溯时才看的归档

Git 策略：

- 只提交骨架与索引模板
- 不默认提交真实 `current.md`、活跃任务详情、归档正文

## 4. 长期知识层

长期知识层位于 `docs/knowledge/`。

职责：

- 保存经整理后的稳定知识
- 保存可复用的原子笔记、索引、术语与接口说明
- 作为项目资产进入 Git

## 信息流

1. 先读全局 `AGENTS.md`
2. 再读项目 `AGENTS.md`
3. 根据项目入口读 `.codex/WORKSPACE_RULES.md`
4. 当前工作状态写入本地 `.codex-memory`
5. 稳定结论再升级到 `docs/knowledge/`

