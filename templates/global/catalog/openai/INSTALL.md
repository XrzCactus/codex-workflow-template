# OpenAI Capability Install Guide

这个文档定义当前机器使用 OpenAI 官方 `skills` / `plugins` 的标准安装与启用流程。

## 目标

把“发现能力 -> 判断用 skill 还是 plugin -> 安装 -> 验证 -> 提升为全局/项目默认”固定成一套可重复流程。

## 一、先判断能力类型

### 优先安装 skill

适用情况：

- 你需要的是某一类任务能力
- 不依赖外部 App 安装面
- 不一定需要额外认证
- 更适合项目级轻量复用

典型例子：

- `pdf`
- `doc`
- `spreadsheet`
- `openai-docs`
- `playwright`
- `notion-knowledge-capture`

### 优先安装 plugin

适用情况：

- 你需要的是平台级集成能力
- 依赖 App、MCP、连接器、认证或插件命令
- 希望直接获得一整套技能包

典型例子：

- `notion`
- `linear`
- `gmail`
- `slack`
- `figma`
- `github`
- `vercel`

## 二、标准检索顺序

每次先按下面顺序查：

1. `catalog/openai/plugins/INDEX.md`
2. `catalog/openai/skills/INDEX.md`
3. 本地缓存源码
   - `vendor_imports/skills/skills/.curated`
   - `.tmp/plugins/plugins`
4. 上游仓库
   - `https://github.com/openai/plugins/tree/main`
   - `https://github.com/openai/skills/tree/main`

## 三、skill 安装流程

### 1. 先确认是否已存在于全局 `~/.codex/skills`

如果已存在：

- 直接使用
- 不重复安装
- 如需修改，优先评估是否应该项目级覆盖

### 2. 若未安装，优先项目级试装

默认原则：

- 当前项目强相关：项目级安装
- 跨项目高频复用：再提升为全局安装

### 3. 安装来源

优先使用：

- 当前机器已缓存的 OpenAI skills 源
- 或官方 `openai/skills`

### 4. 安装完成后验证

至少检查：

- 目录结构完整
- `SKILL.md` 存在
- 能被当前会话发现
- 首次真实任务中能正确触发

## 四、plugin 安装流程

### 1. 先确认 plugin 是否只是“可用但不必安装”

某些场景下：

- 底层 MCP 已经可用
- plugin 安装 UI 可能出现 `app unavailable`
- 但 plugin 内 skill 或 MCP 实际已经足够工作

因此不要把“插件弹窗能否安装”当作唯一判断标准。

### 2. 优先判断 plugin 的真实依赖

安装 plugin 前，先看它是否包含：

- `.codex-plugin/plugin.json`
- `.app.json`
- `.mcp.json`
- `skills/`
- `commands/`
- `agents/`

如果 plugin 主要价值在 `skills/`，而 app 面经常不稳定，则可直接使用其中能力，不必强依赖安装弹窗。

### 3. plugin 安装后验证

至少检查：

- 插件元数据可读
- 插件中的关键 skill 可定位
- 若依赖 App / MCP，认证链路可完成
- 能实际执行一条最小任务

## 五、项目级 vs 全局安装

### 优先项目级

适用情况：

- 只服务当前项目
- 规则与当前项目强绑定
- 还在试用阶段
- 可能与其他项目的默认习惯冲突

### 提升为全局

适用情况：

- 跨项目高频复用
- 行为稳定
- 不容易与项目规则冲突
- 已经在多个任务中验证有效

## 六、验证标准

无论安装的是 skill 还是 plugin，至少满足以下条件之一才算真正可用：

- 能在真实任务里被正确触发
- 能完成一次最小工作流
- 若依赖外部系统，连接和认证已完成
- 输出质量达到继续使用门槛

## 七、失败时的回退路径

### skill 失败

按顺序回退：

1. 看本地是否已有近似 skill
2. 看 plugin 中是否已有同类 skill
3. 直接使用原生工具 / MCP / shell 流程
4. 必要时再做轻量定制

### plugin 失败

按顺序回退：

1. 检查底层 MCP 是否已经可用
2. 直接使用 plugin 内 skill
3. 改走官方 `skills`
4. 把安装问题单独记录，不阻断当前任务推进

## 八、当前机器默认结论

- 当前第三方能力主入口以 OpenAI 官方 `skills` / `plugins` 为准
- `VoltAgent/awesome-agent-skills` 不再作为默认主检索入口
- 遇到外部平台能力，优先先查 plugin
- 遇到任务型能力，优先先查 skill
- 遇到 `app unavailable`，优先验证底层能力是否已能工作，而不是先卡在安装弹窗
