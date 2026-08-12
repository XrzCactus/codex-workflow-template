# 文献编排技能阶段计划

## 阶段目标

- 创建 `research-corpus-pipeline`，复用现有检索、PDF 分析、方法矩阵、证据映射、写作、审计和 Zotero 能力。

## 阶段边界

- In：阶段门、回退、跨系统身份、模板和幂等导入规则。
- Out：重复实现底层检索器、PDF 解析器或 Zotero 客户端。

## 完成条件

- skill 结构验证通过；样例 registry 和标签词表可解析；前向场景能正确路由底层能力。

## 复盘区

- 完成情况：skill、UI metadata、4 类资产、5 个无依赖校验器和分阶段回退契约完成；前向审查与正反例回归通过。
- 关键决策：首批默认定义为 5 篇 `fulltext-ready` pilot；`write-ready` 与 `analysis-ready` 分开，不把 pilot 误称为 corpus 完成。
