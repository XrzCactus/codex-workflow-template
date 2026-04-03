# Third-Party Intake

这份文档用于管理外部能力来源，目标不是“一次装很多”，而是建立一套稳定、可维护、可审查的引入流程。

当前默认主入口不再是第三方聚合仓库，而是 OpenAI 官方两套能力仓库：

- `openai/skills`
- `openai/plugins`

## 核心原则

- 上游仓库是候选来源，不是直接信任源
- 先判断应该用 `skill` 还是 `plugin`
- 优先项目级试装，再决定是否提升为全局
- 平台集成类能力，优先验证底层 MCP / OAuth / connector 是否真实可用
- 不把机器私有配置、密钥、账号信息写入模板仓库

## 当前主入口

- 根入口：`templates/global/THIRD_PARTY_CATALOG.md`
- OpenAI 总索引：`templates/global/catalog/openai/README.md`
- Skills 索引：`templates/global/catalog/openai/skills/INDEX.md`
- Plugins 索引：`templates/global/catalog/openai/plugins/INDEX.md`
- 安装流程：`templates/global/catalog/openai/INSTALL.md`
- 需求映射：`templates/global/catalog/openai/WORKFLOW_MAP.md`

## 标准检索顺序

1. 先看 `plugins/INDEX.md`
2. 再看 `skills/INDEX.md`
3. 再看本地缓存源码
4. 最后再回到上游仓库补查

这样做的原因：

- 先判断是否存在更完整的插件级工作流
- 避免把“任务能力”和“平台集成能力”混在一起找
- 优先查已经整理过的本地索引，而不是每次重新翻上游仓库

## 何时优先 plugin

适用于：

- Notion、Slack、Figma、GitHub、Vercel 这类外部平台集成
- 依赖 App、MCP、OAuth、connector、命令集
- 需要一整套内置 skills / commands / agent 配套能力

## 何时优先 skill

适用于：

- PDF、DOCX、表格、研究、调试、审查、部署等任务型能力
- 不依赖 plugin 安装面也能工作
- 更适合项目级轻量复用

## 关于 `app unavailable`

如果 plugin 安装时显示 `app unavailable`，不要直接把它等同于“能力不可用”。

优先检查：

- 底层 MCP 是否已可用
- plugin 中的 skill 是否可以直接用
- 是否可以改走官方 `skill`

也就是说，不要被安装弹窗阻断整个任务推进。

## 安装优先级

默认顺序：

1. 项目级 `.codex/skills/`、`.codex/plugins/` 或项目内接入方式
2. 全局 `~/.codex/skills/`、`~/.codex/plugins/`

原因：

- 降低对其他项目的影响
- 更容易验证是否真的适合当前工作流
- 出现命名冲突时，项目级覆盖更安全

## 风险检查表

引入前至少检查：

- 是否会读写你不希望触达的目录
- 是否依赖外部服务、账号或联网权限
- 是否会改变提交流或默认行为
- 是否会碰到 PDF / Word / PPT 等已有提交边界
- 是否与当前 `.codex` 路径约定兼容

## 维护规则

- 新增来源时，先更新 `THIRD_PARTY_CATALOG.md` 与对应 `catalog/.../INDEX.md`
- 不在根入口抄整份上游仓库，只维护检索入口和决策规则
- 若某个能力长期稳定高频使用，再决定是否升级为全局默认
- 若某个能力仅服务当前项目，就保持项目级，不提升

## 与 repo-managed skills 的关系

- `skills/` 目录存放的是这个模板仓库自己维护的稳定技能
- `templates/global/catalog/openai/` 用于索引 OpenAI 官方能力来源
- 二者可以并存，不互相替代
