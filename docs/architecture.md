# 架构说明

这套工作流按信息职责分成四层；这些信息层不等同于项目 agent 的管理层级。

## 1. 全局层

全局层位于用户目录，当前默认实现路径是 `~/.codex`。

职责：

- 保存个人长期默认规则
- 保存跨项目复用的 `agents` / `skills`
- 保存机器级 `config.toml`
- 保存跨项目可复用、且不含私密凭证的 MCP 配置
- 保存第三方能力检索入口与官方能力索引
- 保存不会进入项目仓库的本机私有覆盖

推荐文件：

- `~/.codex/AGENTS.md`
- `~/.codex/config.toml`
- `~/.codex/THIRD_PARTY_CATALOG.md`
- `~/.codex/catalog/openai/`
- `~/.codex/agents/`
- `~/.codex/skills/`
- `~/.codex/local/`

说明：

- 官方文档有时会使用 `~/.agents` 的说法
- 当前模板默认兼容本机已经在使用的 `~/.codex`
- 像 hosted Notion MCP 这种基于 OAuth 的安全入口，可以放在 `~/.codex/config.toml`

## 2. 项目层

项目层位于项目根目录。

职责：

- 定义项目入口规则
- 定义项目级 `.codex` 配置与工作区规则
- 明确该项目的知识沉淀路径与工作记忆路径
- 保存只对当前项目接入方式有意义的恢复说明或集成约定
- 可选维护只适用于当前项目的 `.codex/agents/` 或 `.codex/skills/`

推荐文件：

- `AGENTS.md`
- `.codex/config.toml`
- `.codex/WORKSPACE_RULES.md`
- `.codex/NOTION_MCP_RECOVERY.md`
- `.codex/agents/`
- `.codex/skills/`
- `.codex/local/`
- `docs/项目文件与资料总索引.md`（长期、多版本或资料复杂项目）

对于长期项目，项目总索引负责统一登记当前主文档、历史版本、参考资料、资料等级和已知问题。详细规则见 [file-status-and-material-index-governance.md](file-status-and-material-index-governance.md)。

项目明确启用 [模块协作](modular-project-workflow.md) 后，主协调与职责模块默认组成两级组织。模块图登记责任和入口，总计划表达跨模块里程碑，专业方法继续由对应 skills 提供。根规则只保存共同边界与角色路由；模块和成果任务在启动时显式声明身份、维护范围并读取局部规则。

## 3. 工作记忆层

工作记忆层位于 `.codex-memory/`，只承载当前任务与短中期上下文。

职责：

- 记录当前状态
- 维护稳定规则索引
- 维护活跃任务索引
- 存放需要追溯时才看的归档

Git 策略：

- 只提交骨架与索引模板
- 不默认提交真实 `current-state.md`（旧项目可能使用 `current.md`）、模块/活跃任务详情、归档正文

模块协作使用项目摘要与模块/成果任务摘要，分别指向权威计划、决策和验证记录，不重复维护完整状态台账。共享决定及接口必须能从参与工作区访问，不仅保存在某个私有摘要中。原生 Codex memory 仍是独立的回忆辅助层。

## 4. 长期知识层

长期知识层位于 `docs/knowledge/`。

职责：

- 保存经整理后的稳定知识
- 保存可复用的原子笔记、索引、术语与接口说明
- 作为项目资产进入 Git

## 信息流

1. 先读全局 `AGENTS.md`
2. 再读项目 `AGENTS.md`
3. 根据项目入口读取 `.codex/WORKSPACE_RULES.md`
4. 如果任务涉及现成能力检索，继续查 `THIRD_PARTY_CATALOG.md` 与 `catalog/openai/`
5. 当前工作状态写入本地 `.codex-memory`
6. 稳定结论再升级到 `docs/knowledge/`

## 可复用资产与安装副本

- 本仓库 `skills/` 是 repo-managed skills 的权威来源。
- `~/.codex/skills/` 是本机安装副本，因此其他本地项目无需再次复制同一 skill。
- 使用 `scripts/sync_global_skills.py check <skill...>` 比较递归 SHA-256；使用 `install` 安装缺失 skill。
- 已存在且不同的 skill 默认不覆盖；确认后使用 `--replace`，脚本先在 `~/.codex/backups/` 创建备份。
- 项目只实例化 skill `assets/` 中实际需要的 registry、manifest 或报告模板，不复制 skill 本体。
