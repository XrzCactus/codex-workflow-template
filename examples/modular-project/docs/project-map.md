# 演示项目模块职责索引

## Modules

| 模块 ID | 职责 | 规则入口 | 计划 | 维护范围 |
| --- | --- | --- | --- | --- |
| `model` | 定义演示模型输入输出与假设 | [规则](../modules/model/AGENTS.md) | [计划](../modules/model/plan.md) | `modules/model/**`, `docs/interfaces/model-output.md` |
| `validation` | 按接口设计验证检查并记录证据 | [规则](../modules/validation/AGENTS.md) | [计划](../modules/validation/plan.md) | `modules/validation/**` |

## Interface

| ID | 提供方 | 使用方 | 权威文件 | 验收条件 |
| --- | --- | --- | --- | --- |
| `IF-MODEL-01` | `model` | `validation`, `REPORT-01` | [接口](interfaces/model-output.md) | 字段、单位、版本和适用边界齐全 |

## Deliverable

| ID | 主稿负责人 | 技术证据负责模块 | 权威文件 | 状态 |
| --- | --- | --- | --- | --- |
| `REPORT-01` | `deliverable:report` | `model`, `validation` | [主稿](reports/cross-module-report.md) | `active` |
