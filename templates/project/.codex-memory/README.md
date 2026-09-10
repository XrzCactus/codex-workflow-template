# Working Memory Skeleton

这个目录保存项目的短期恢复信息和索引，不是共享计划、证据或长期知识的第二套台账。

## Recovery Entry

- 新项目统一使用 `current-state.md` 作为当前状态入口，并默认不提交。
- 若旧项目仍使用 `current.md`，只在本 README 中链接其真实路径以便发现；不要仅为改名批量搬迁历史内容。
- `current-state.md` 只写当前目标、角色、模块 ID、依据计划、维护范围、下一步和阻塞的短摘要。

## Suggested Layout

- `current-state.md`：项目级恢复摘要，本地保存
- `modules/<module-id>.md`：模块短摘要、当前维护者和正式计划指针，本地保存
- `tasks/<task-id>.md`：任务短摘要、成果负责人和正式文件指针，本地保存
- `tasks/index.md`：任务摘要格式和索引骨架，可提交
- `spec/index.md`：稳定规则与正式契约的指针，可提交
- `archive/`：已结束的本地摘要，按需保存

本机 task/thread ID 只写在未提交的 `current-state.md`、模块摘要或任务摘要中。提交的模板和索引只保留占位符。

## Storage Rules

- 需要多人读取的计划、决定、接口、证据和成果写入 `docs/`、模块目录或项目约定的正式位置。
- 工作记忆只保留短摘要和指针，不复制正式文件内容，不建立独立状态台账。
- 稳定知识进入 `docs/knowledge`；稳定跨任务流程才升级到 skill 或项目规则。
- 任务恢复时从本 README 开始，只读取与当前角色、模块或成果相关的链接。

## Legacy Entry

- 旧状态入口：`<若存在，填写 current.md 或其他真实路径；否则删除本行>`
