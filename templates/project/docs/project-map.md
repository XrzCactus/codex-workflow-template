# <项目名称>模块职责索引

本文件是项目组织边界、维护责任和跨模块接口的统一入口。默认只使用项目协调层和职责模块层；确需长期稳定子模块时再增加第三层。

## Project Coordination

- 项目目标：`<path or statement>`
- 项目总计划：`<path>`
- 协调角色：`<role or owner>`
- 阶段 / 里程碑入口：`<project plan path or milestone index link>`
- 正式成果登记：`<path>`

## Modules

| 模块 ID | 类型 | 职责 | 规则入口 | 模块计划 | 维护范围 | 当前维护者 |
| --- | --- | --- | --- | --- | --- | --- |
| `<module-id>` | `<功能 / 共享支撑 / 成果交付>` | `<responsibility>` | `<AGENTS.md path>` | `<plan path>` | `<paths>` | `<role or local pointer>` |

资料目录、协调文档、任务清单、阶段、里程碑和临时子代理不单独登记为模块，除非它们已经形成长期稳定职责和明确接口。

## Cross-Module Interfaces

| Interface ID | 提供方 | 使用方 | 权威文件 | 变更协调人 | 验收条件 |
| --- | --- | --- | --- | --- | --- |
| `<interface-id>` | `<module-id>` | `<module/deliverable-id>` | `<path>` | `<role>` | `<condition>` |

## Deliverables

若项目已有统一文件与资料总索引，本节只链接该索引中的成果登记，不另维护一份状态表；没有统一索引时再使用下表。

| 成果 ID | 主稿负责人 | 技术证据负责模块 | 权威文件 | 状态 |
| --- | --- | --- | --- | --- |
| `<deliverable-id>` | `<deliverable role>` | `<module IDs>` | `<path>` | `<planned | active | review | done>` |

成果负责人维护主稿和整合状态；各技术模块继续对其提供的证据和技术表述负责。

## Key-Event Sync

发生接口或承诺变化、阻塞、阶段切换、成果状态变化、证据失效时，更新对应权威文件及所有受影响计划。动态会话信息只在 `.codex-memory` 留短摘要和正式文件指针。
