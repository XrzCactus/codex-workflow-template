# OpenAI Skills Index

本索引面向“按需求找 skill”。

本地源码根目录：

- `vendor_imports/skills/skills/.curated`

## 按需求检索

### 文档与内容处理

- `pdf`
  - PDF 读取、生成、渲染校验、结构化提取

- `doc`
  - `.docx` 创建、编辑、格式保真修改

- `spreadsheet`
  - 表格分析、公式处理、结构化数据整理

- `slides`
  - `.pptx` 幻灯片创建与编辑

- `speech`
  - 语音相关任务

- `transcribe`
  - 音视频转写

### Notion 工作流

- `notion-knowledge-capture`
  - 把对话、笔记、决策沉淀到 Notion

- `notion-research-documentation`
  - 从 Notion 聚合研究并形成结构化文档

- `notion-spec-to-implementation`
  - 把 Notion 规格说明转成计划、任务和进度跟踪

- `notion-meeting-intelligence`
  - 结合 Notion 上下文准备会议材料

### 设计与前端

- `frontend-skill`
  - 落地高质量网页、界面、演示页

- `imagegen`
  - 生成或编辑位图图像

- `screenshot`
  - 系统级截图

- `playwright`
  - 终端里自动化浏览器操作

- `playwright-interactive`
  - 持久化浏览器 / Electron 交互调试

### Figma 相关

- `figma`
- `figma-use`
- `figma-implement-design`
- `figma-generate-design`
- `figma-generate-library`
- `figma-code-connect-components`
- `figma-create-design-system-rules`
- `figma-create-new-file`

适合设计到代码、代码到设计、设计系统建设、Figma 资产读写。

### 开发与工程辅助

- `openai-docs`
  - 优先查 OpenAI 官方文档

- `gh-address-comments`
  - 处理 GitHub PR 评论

- `gh-fix-ci`
  - 排查 GitHub Actions CI

- `security-best-practices`
  - 安全最佳实践审查

- `security-ownership-map`
  - 安全视角的代码所有权分析

- `security-threat-model`
  - 威胁建模

- `jupyter-notebook`
  - 新建或编辑 `.ipynb`

### 部署与平台

- `cloudflare-deploy`
- `netlify-deploy`
- `render-deploy`
- `vercel-deploy`

适合部署、托管、发布、平台配置。

### 其他常用

- `linear`
  - Linear 任务管理

- `sentry`
  - Sentry 只读观测

- `chatgpt-apps`
  - ChatGPT Apps SDK 应用搭建

- `aspnet-core`
  - ASP.NET Core 开发与评审

- `develop-web-game`
  - Web 游戏开发与测试闭环

## 当前本地缓存清单

当前缓存目录下可见的官方 skills 包括：

- `aspnet-core`
- `chatgpt-apps`
- `cloudflare-deploy`
- `develop-web-game`
- `doc`
- `figma`
- `figma-code-connect-components`
- `figma-create-design-system-rules`
- `figma-create-new-file`
- `figma-generate-design`
- `figma-generate-library`
- `figma-implement-design`
- `figma-use`
- `frontend-skill`
- `gh-address-comments`
- `gh-fix-ci`
- `imagegen`
- `jupyter-notebook`
- `linear`
- `netlify-deploy`
- `notion-knowledge-capture`
- `notion-meeting-intelligence`
- `notion-research-documentation`
- `notion-spec-to-implementation`
- `openai-docs`
- `pdf`
- `playwright`
- `playwright-interactive`
- `render-deploy`
- `screenshot`
- `security-best-practices`
- `security-ownership-map`
- `security-threat-model`
- `sentry`
- `slides`
- `sora`
- `speech`
- `spreadsheet`
- `transcribe`
- `vercel-deploy`
- `winui-app`
- `yeet`

## 使用建议

- 先按需求分类定位，再进入具体 skill 目录查看 `SKILL.md`
- 若某个能力长期稳定高频使用，再决定是否提升为全局默认
- 若需求同时涉及平台连接和任务工作流，优先先查 plugin，再补 skill
