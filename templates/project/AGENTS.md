# Project Codex Entry

本文件只定义项目共同规则、Source of Truth 和角色入口。默认管理模式为 `standard`；只有项目明确采用模块协作时才改为 `modular`。模块特有约定写在对应模块的 `AGENTS.md`；不要把每个会话默认设为项目总负责人。

## Management Mode

- 当前模式：`standard | modular`（默认 `standard`，由项目确认后启用 `modular`）
- `standard`：沿用项目现有计划、任务和维护边界，不要求创建模块、项目地图或角色声明。
- `modular`：启用下文的模块读序、角色声明、组织权限、跨模块接口与关键事件同步规则。

## Read Order

1. `.codex/WORKSPACE_RULES.md`（若存在）
2. `docs/project-map.md`（`modular` 模式且存在时）
3. `docs/knowledge/index.md`（若存在）
4. `.codex-memory/README.md`（若存在；只读取当前任务相关链接）
5. 当前角色对应的项目计划、模块计划、任务或成果文件
6. 若承担模块工作，显式读取项目地图登记的模块 `AGENTS.md`

进入模块目录、改变 shell 工作目录或看到模块标题，都不表示模块规则已经加载。

## Start Declaration

仅在 `modular` 模式下，启动持续性工作时记录以下信息；一次性小任务可直接执行。

- 角色：`coordinator | module | deliverable`
- 模块 ID：`<module-id | none>`
- 成果 ID：`<deliverable-id | none>`
- 依据计划：`<path>`
- 维护范围：`<owned paths>`
- 协作接口：`<paths or interface IDs>`

同一会话可以承担多个明确角色，但每个角色的维护范围必须可区分。需要模块协调时使用 `$modular-project-coordination`。

## Source Of Truth

- 项目目标与完成标准：`{path}`
- 项目总计划：`{path}`
- 模块职责与接口：`docs/project-map.md`
- 当前状态入口：`.codex-memory/current-state.md`
- 领域知识入口：`{path}`
- 数据与接口契约：`{path}`
- 验证入口：`{command or path}`
- 正式成果登记：`{path}`

## Organization And Authority

本节只适用于 `modular` 模式。

- 默认两层：项目协调层和职责模块层；只有长期、稳定且确有独立接口的子模块才增加第三层。
- 模块按功能、共享支撑或成果交付划分。资料目录、协调文档、清单、阶段和临时子代理不会自动形成组织层级。
- `coordinator` 维护项目目标、项目总计划、模块边界、跨模块接口和统一登记，不代替模块完成其专业判断。
- `module` 在模块约定和维护范围内自主工作；跨模块接口、对外承诺、共享格式或依赖变化先协调并写入共享文件。
- `deliverable` 负责指定正式成果的主稿、整合和交付状态；提供证据的技术模块仍负责其证据、计算和技术表述正确性。
- 重大超范围取舍，以及长期模块的新增、删除、拆分或合并，由用户决定；已有明确授权时直接执行，不重复审批。

## Shared Workspace

共享工作区规则始终适用；其中模块维护责任、跨模块接口和成果角色只在 `modular` 模式下适用。

- 默认在共享工作区协作，并在 `docs/project-map.md` 指定文件或目录维护责任。
- 保留他人已有改动。发生写入重叠时，按需交接单个文件、调整维护范围或使用隔离工作区。
- 关键事件应同步到所有受影响的计划或共享接口文件：接口变化、承诺变化、阻塞、阶段切换、成果状态变化和证据失效。
- 必须共享的计划、决定、接口和证据写入团队可访问的正式文件；`.codex-memory` 只保留短摘要和恢复指针，不复制独立状态台账。

## Planning

- `modular` 模式的计划粒度为项目总计划 → 模块计划 → 短期执行清单。
- `modular` 模式下，阶段和里程碑横跨模块，在项目总计划中表达；不要为每个阶段复制一套模块组织。
- 小型局部任务直接执行。长期多阶段计划使用 `$layered-project-planning`，模块协作使用 `$modular-project-coordination`。

## Workflow Routes

- 程序开发、反复故障修复、重构与软件验收按 `$spec-coding` 分级，从已有成果继续。小改动聚焦验证，重要里程碑独立审查，最终对照原始需求验收。
- 文档版本和资料总索引治理使用 `$file-status-governance`。
- 长期文献语料、Zotero、证据卡和引用闭环使用 `$research-corpus-pipeline`。
- 进入比较、报告或决策的科研计算使用 `$scientific-experiment-governance`。
- 周报、阶段总结和发布报告使用 `$verified-project-reporting`，并以项目事实源为依据。

## Verification

- `{focused test/lint/type/format commands}`
- `{acceptance evidence and output locations}`

## Project Boundaries

- `{runtime, dependency, license, data, unit, confidentiality, or external-system boundary}`
- `{paths or artifacts that must not be edited or committed}`
- `{project-specific failure and compatibility rules}`

## Commit Boundaries

- `{project-specific commit, large-file, binary, or generated-output rules}`
