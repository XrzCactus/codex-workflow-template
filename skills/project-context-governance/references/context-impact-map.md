# 上下文影响图

## 节点类型

| 类型 | 含义 | 示例 |
| --- | --- | --- |
| `SOT` | 内容或数据权威源 | MAIN Markdown、冻结规格、原始数据 |
| `PLAN` | 项目、模块与执行状态 | 项目总计划、模块计划、执行清单、checkpoint |
| `STATE` | 项目、模块或成果任务的轻量恢复入口 | `.codex-memory/current-state.md`、索引登记的 legacy `current.md` 或模块入口 |
| `DERIVED` | 从主源派生的交付物 | DOCX、PDF、PPTX、图表、导出表 |
| `EVIDENCE` | 支撑主张的材料 | 文献卡、试验结果、审查记录 |
| `INDEX` | 定位和状态路由 | 项目文件总索引、知识入口 |
| `EXTERNAL` | 外部系统真源或镜像 | Zotero、Notion、连接器数据 |

## 关系类型

- `governs`：规则或规格约束对象。
- `derives_from`：交付物从主源生成。
- `supports`：证据支撑主张。
- `verifies`：审查或测试验证对象。
- `supersedes`：后继版本替代前序工作入口。
- `maps_to`：跨系统对象或索引映射。
- `summarizes`：状态或记忆只概括并指向主源，不复制任务、决定或证据台账。

## 变更前最小检查

写成一行即可：

`变更节点 -> 受影响关系 -> 必须同步 -> 明确不改`

示例：

`MAIN Markdown -> derives_from -> DOCX 与终审记录 -> 历史 v0.5 不改`

只在三类及以上下游对象受影响时画图或表；简单单文件修改用一句话说明即可。

跨模块关系变化还应检查项目级共享协调记录。私有 memory 或未同步任务笔记不能作为其他模块的唯一通知来源。
