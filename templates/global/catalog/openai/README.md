# OpenAI Capability Index

这个目录是当前机器对 OpenAI 官方能力仓库的统一检索入口。

## 目标

把下面两类能力放到一套固定结构里：

- `openai/skills`
  - 面向任务能力
  - 适合按需求检索、按项目安装、按工作流触发

- `openai/plugins`
  - 面向集成能力
  - 适合带 App、MCP、连接器、命令、插件内技能包的场景

## 本地来源

- Skills 本地缓存：`vendor_imports/skills`
- Plugins 本地缓存：`.tmp/plugins`

## 检索顺序

1. 先看 `plugins/INDEX.md`
   - 判断有没有更完整的插件级能力包

2. 再看 `skills/INDEX.md`
   - 判断有没有更轻量的单项 skill

3. 如果索引里没有，再去源码目录补充
   - `vendor_imports/skills/skills/.curated`
   - `.tmp/plugins/plugins`

## 安装与使用原则

- 需求更像“连接外部系统”时，优先找 plugin
- 需求更像“完成一类任务”时，优先找 skill
- plugin 如果依赖 app surface，安装时可能受产品面限制
- skill 更适合作为项目级或全局级能力沉淀

## 当前子目录

- `skills/INDEX.md`
  - OpenAI 官方 skills 的需求索引

- `plugins/INDEX.md`
  - OpenAI 官方 plugins 的需求索引
