# 新项目接入指北

本指北用于把模板仓接入一个新项目。

## 目标

接入完成后，你应能清楚区分：

- 全局规则放哪里
- 项目规则放哪里
- 本机私有配置放哪里
- 当前工作记忆放哪里
- 长期知识沉淀放哪里
- 新任务如何描述
- 复杂任务何时先写计划
- 现成能力应该从哪里开始检索

## 项目层接入步骤

1. 在项目根目录复制 `templates/project/` 中的文件与目录结构
2. 把 `templates/project/.gitignore` 合并到项目根 `.gitignore`
3. 在项目的 `docs/` 中复制以下模板文档：
   - [task-template.md](task-template.md)
   - [plan-template.md](plan-template.md)
   - [plan-hierarchy.md](plan-hierarchy.md)
   - [review-checklist.md](review-checklist.md)
   - 如果项目经常采用“手动检索 + Codex 归纳”，再复制 [manual-search-synthesis-workflow.md](manual-search-synthesis-workflow.md)
   - 如果项目需要完整的研究综述与方法归纳流程，再复制 [research-review-to-method-synthesis-workflow.md](research-review-to-method-synthesis-workflow.md) 和 `templates/project/docs/plans/research-review/`
   - 如果项目会长期积累多版本文档与资料，再复制 [file-status-and-material-index-governance.md](file-status-and-material-index-governance.md) 和 `templates/project/docs/项目文件与资料总索引.md`
4. 在本机创建项目级 `.codex/local/`
5. 根据项目实际情况修改项目根 `AGENTS.md`
6. 根据项目实际情况修改 `.codex/WORKSPACE_RULES.md`
7. 保留 `.codex-memory/` 骨架，但不要把真实当前状态写进版本库
8. 开始把稳定知识整理到 `docs/knowledge/`
9. 如果项目已有中长期推进需要，创建 `docs/plans/` 并建立至少一份项目总 plan
10. 如果项目需要接入 hosted Notion MCP，保留 `.codex/config.toml` 里的 `notion` 配置，并同步 `.codex/NOTION_MCP_RECOVERY.md`
11. 如果项目采用职责模块协作，按 [模块协作工作流](modular-project-workflow.md) 确认模块职责，使用模块索引与 `templates/module/AGENTS.md`，建立项目与模块接续入口。只实例化活跃且实际需要的文件；已有计划和旧状态入口通过链接接入。

## 全局层接入步骤

1. 新环境使用 `templates/global/AGENTS.md`；已有环境先比较差异，再合并本次相关规则，保留用户已有约定
2. 参考 `templates/global/config.toml` 整理全局配置
3. 复制 `templates/global/THIRD_PARTY_CATALOG.md` 到 `~/.codex/THIRD_PARTY_CATALOG.md`
4. 复制 `templates/global/catalog/openai/` 到 `~/.codex/catalog/openai/`
5. 如需维护全局 `agents` / `skills`，创建 `~/.codex/agents/` 与 `~/.codex/skills/`
6. 在 `~/.codex/local/` 保存个人 provider、机器差异与私有说明
7. 如启用 hosted Notion MCP，完成配置后运行 `codex mcp login notion`

## 第三方能力接入顺序

遇到“这件事可能已经有现成能力”时，优先按下面顺序查：

1. `~/.codex/catalog/openai/plugins/INDEX.md`
2. `~/.codex/catalog/openai/skills/INDEX.md`
3. 本地缓存源码
4. 上游仓库

默认判断规则：

- 平台集成类需求先查 plugin
- 任务型能力先查 skill
- plugin 若出现 `app unavailable`，先验证底层能力是否已能工作

## Skills 接入

1. skills 作为仓库资产保存在 `skills/`
2. 真正使用时，将目标 skill 目录复制到 `~/.codex/skills/`
3. 当前环境默认使用 `~/.codex/skills`
4. 如果参考官方文档，也可把这理解为与 `.agents/skills` 对应的一层
5. 如需标准化 Notion MCP 的连接、恢复与验收，优先使用 `skills/notion-mcp-connect/`
6. 文献项目直接调用全局 `research-corpus-pipeline`；只有项目缺少等价契约时，才从 skill 的 `assets/` 实例化 registry 或 tag 模板
7. 科研计算进入正式报告或决策前，调用 `scientific-experiment-governance` 并在项目约定的 `runs/` 或等价目录实例化 run 模板
8. 周报和阶段报告调用 `verified-project-reporting`；事实 ledger 放在项目内，skill 本体继续保留在全局目录
9. 模块协作安装 `modular-project-coordination` 及其需要的计划/上下文能力，项目根规则声明是否启用；它不依赖修改模型、并发或原生记忆参数

## 私有边界

- 真实 `config.toml` 可以比模板更复杂，但敏感项只留在本机
- 真实 `.codex-memory` 内容默认不提交
- 真实示例不要覆盖模板仓中的脱敏示例

## 首次会话建议

先使用已加载的 AGENTS.md 链，读取存在的 WORKSPACE_RULES.md；从知识索引与当前状态索引仅打开任务相关链接。小型任务直接执行。需要任务说明、计划层级、评审或特定研究治理时，再读取对应模板和工作流，不在每次新会话全量加载所有模板。

模块或成果对话在启动说明中指定角色、负责 ID、规则和计划入口、维护范围。明确读取所负责模块的规则，不能仅靠任务标题、目录名称或 shell 中切换目录推断已加载指令。对话 ID 等本机映射留在未提交的接续记录中；共享决定和验收依据必须能从参与工作区访问。新项目使用 `current-state.md`，旧 `current.md` 通过索引继续读取；需要更名时同步修复引用。
