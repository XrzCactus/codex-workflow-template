# Codex 全局科研工作流优化设计

状态：`APPROVED`

## 架构与边界

采用四层结构：

1. 全局 `AGENTS.md`：只负责触发、Source of Truth 和安全边界。
2. 编排 skill：组织端到端流程、阶段门和回退。
3. 原子 skill/plugin：完成检索、PDF 分析、矩阵、写作、Zotero、文档渲染等任务。
4. 项目模板：保存 schema、manifest 和报告结构，由项目实例化。

模板仓是可复用资产的权威来源；`~/.codex` 是本机安装副本。机器路径、凭证、信任目录和 app 生成配置不回写模板。

## 领域对象

### CorpusRecord

- `record_id`：项目内稳定 ID，创建后不因题名或文件名变化而改变。
- `source_type`：`paper|patent|standard|report|dataset|other`。
- `canonical_id`：DOI、专利族或项目批准的规范标识。
- `zotero_item_key`、`bibtex_key`、`attachment_key`：Zotero 跨系统身份；`attachment_key` 仅表示 primary full text。
- `fulltext_asset_id`：全文不存入 Zotero 时，指向项目批准的不可变外部资产。
- `card_path`：本地证据卡路径。
- `status`：流水线状态。
- `role`、`project_tags`、`last_verified`：处理和治理字段。

### ExperimentRun

- `run_id`：`YYYYMMDDTHHMMSSZ-<short-id>` 或项目已有稳定格式。
- `code_identity`：commit、版本或源码哈希。
- `inputs`、`config`、`environment`、`randomness`、`outputs`。
- `verification`：检查、结果、证据路径和总体状态。

### VerifiedStatusItem

- `item_id`、`status`、`claim`、`evidence_paths`、`as_of`。
- 无证据的内容只能进入 `unknown` 或 `recommendation`。

## 核心流程

### 文献流水线

`protocol -> candidate -> screened-in -> metadata-verified -> zotero-linked -> fulltext-ready -> analyzed -> matrix-ready -> cited`

Zotero 导入使用幂等批次：冻结导入 manifest、按规范标识查重、指定 collection key、执行写入、读回 item key/数量、记录差异。Connector 超时不等同于失败。

### 科研试验

正式运行先冻结输入和配置，再执行计算；验证报告与输出一起生成。图表只能引用已登记 run。临时探索可以轻量处理，但进入报告、对比或决策前必须升级为正式 run。

### 事实驱动报告

先发现事实源，再建立 evidence ledger，然后生成状态报告。文档发布进一步执行引用、交叉引用、图表谱系和渲染检查。

## 接口与文件

- `research-corpus-pipeline/assets/corpus-registry.csv`
- `research-corpus-pipeline/assets/fulltext-acquisition-ledger.csv`
- `research-corpus-pipeline/assets/corpus-events.csv`
- `research-corpus-pipeline/assets/zotero-tag-vocabulary.yaml`
- `scientific-experiment-governance/assets/run_manifest.schema.json`
- `scientific-experiment-governance/assets/figure_lineage.csv`
- `verified-project-reporting/assets/status-evidence-ledger.csv`
- `verified-project-reporting/assets/report-template.md`

模板使用相对路径和占位符，不含真实项目数据。

## 安全与隐私

- 写入 Zotero、安装扩展、修改自动化和全局配置均使用精确目标与修改前备份。
- 不批准 Sci-Hub 或绕过访问限制的获取路径。
- Zotero AI/翻译/下载扩展不得处理未公开专利或敏感内部材料，除非其数据边界已单独确认。
- 自动化保持只读；任何文件或外部系统写入必须由后续任务明确授权。

## 验证设计

- 结构：skill quick validation、YAML/JSON/CSV/TOML 解析。
- 行为：每个 skill 至少一个隔离式样例任务。
- 一致性：仓库 skill 和本机安装副本做递归哈希比较。
- Zotero：status、扩展存在性、导出能力和只读 inventory 检查。
- 跨项目：对代表性项目运行 read-only preflight，验证规则能复用而不要求复制全局内容。
