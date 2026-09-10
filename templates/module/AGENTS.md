# Module Codex Entry

本文件定义一个职责模块的局部约定。先读取项目根 `AGENTS.md` 和 `docs/project-map.md`，再读取本文件；不能假定仅切换 shell 目录就已加载这些规则。

## Module Identity

- 模块 ID：`<module-id>`
- 模块类型：`<functional | shared-support | deliverable>`
- 模块目标：`<stable responsibility>`
- 模块计划：`<path>`
- 维护范围：`<owned paths>`

## Interfaces

| Interface ID | 方向 | 对端模块 / 成果 | 权威文件 | 兼容或验收条件 |
| --- | --- | --- | --- | --- |
| `<id>` | `<provides | consumes>` | `<id>` | `<path>` | `<condition>` |

## Local Authority

- 模块可在本文件、项目地图和模块计划确定的范围内自主选择实现与执行方式。
- 跨模块接口、共享格式、外部承诺或维护范围变化，先与协调角色同步并更新权威文件。
- 重大超范围取舍或长期模块增删、拆分、合并由用户决定；已有明确授权时直接执行，不重复审批。

## Verification And Handoff

- 模块验证入口：`<command or path>`
- 输出证据位置：`<path>`
- 向其他模块交接时记录版本/日期、输入、输出、已验证范围、未知项和接收方下一步。
- 接口、证据有效性、阻塞或对外承诺变化属于关键事件，应同步到受影响计划和成果负责人。
