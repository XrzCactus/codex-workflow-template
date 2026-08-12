# 验证矩阵

| 需求 | 验证方法 | 预期证据 | 状态 |
| --- | --- | --- | --- |
| `GWF-001,002,004..006` | 文献 skill 结构、批次/registry/全文/event/联合门正反例、Zotero status | `scripts/test_workflow_skill_contracts.py`、本机私有验收记录 | `passed` |
| `GWF-003` | Better BibTeX 包来源、兼容范围与 SHA-256；安装、重启、手工导出 | 本机私有 Zotero 状态记录；两次 720 条 Better BibTeX 导出字节一致 | `passed` |
| `GWF-101..104` | 正式 run 正反例、validation report、图表谱系与科学验证清单 | `scripts/test_workflow_skill_contracts.py` | `passed` |
| `GWF-201..204` | 事实源发现回归、evidence ledger 正反例、报告模板和自动化只读审查 | 回归脚本、自动化定义、本机私有验收记录 | `passed` |
| `GWF-301` | `quick_validate.py` 验证三个 skill | validator output | `passed` |
| `GWF-302` | repo/global 递归 SHA-256 对比 | `~/.codex/backups/*skill*manifest*.json` | `passed` |
| `GWF-303` | 全局入口人工审查和触发场景测试 | `templates/global/AGENTS.md`、本机私有验收记录 | `passed` |
| `GWF-304` | 备份存在性、敏感字段和现有 diff 保留检查 | `~/.codex/backups/`、git status | `passed` |
| 跨项目复用 | 四类代表项目 read-only preflight | `~/.codex/local/global-workflow-optimization-acceptance.md` | `passed-with-project-gaps` |
