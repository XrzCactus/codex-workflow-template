# OpenAI Plugins Index

本索引面向“按需求找 plugin”。

本地源码根目录：

- `.tmp/plugins/plugins`

## 按需求检索

### 办公协作与知识管理

- `notion`
  - Notion 规划、研究、会议、知识沉淀

- `linear`
  - Linear 项目与任务协作

- `slack`
  - Slack 读取、协作、上下文整合

- `teams`
  - Microsoft Teams 协作

- `sharepoint`
  - SharePoint 文档与站点相关工作流

- `gmail`
  - Gmail 邮件工作流

- `outlook-email`
  - Outlook 邮件工作流

- `google-calendar`
  - Google Calendar 日程相关能力

- `outlook-calendar`
  - Outlook Calendar 日程相关能力

- `google-drive`
  - Google Drive / Docs / Slides 相关能力

- `box`
  - Box 文档与内容工作流

- `jam`
  - Jam 调试 / 反馈流

### 设计与内容

- `figma`
  - Figma 设计到代码、Code Connect、设计系统

- `canva`
  - Canva 设计内容工作流

### 开发平台与云服务

- `github`
  - GitHub 集成工作流

- `vercel`
  - Vercel 开发与部署

- `netlify`
  - Netlify 部署工作流

- `cloudflare`
  - Cloudflare 平台能力

- `sentry`
  - Sentry 观测与问题排查

- `stripe`
  - Stripe 支付相关能力

- `hugging-face`
  - Hugging Face 模型与推理相关能力

### 应用构建类

- `build-web-apps`
  - Web 应用开发全链路辅助

- `build-ios-apps`
  - iOS / SwiftUI 开发辅助

- `game-studio`
  - 游戏工作流

- `test-android-apps`
  - Android 应用测试相关能力

## 当前本地缓存清单

当前缓存目录下可见的官方 plugins 包括：

- `box`
- `build-ios-apps`
- `build-web-apps`
- `canva`
- `cloudflare`
- `figma`
- `game-studio`
- `github`
- `gmail`
- `google-calendar`
- `google-drive`
- `hugging-face`
- `jam`
- `linear`
- `netlify`
- `notion`
- `outlook-calendar`
- `outlook-email`
- `sentry`
- `sharepoint`
- `slack`
- `stripe`
- `teams`
- `test-android-apps`
- `vercel`

## 选型建议

- 优先 plugin：
  - 当需求依赖 App、连接器、认证、MCP、命令集、成套技能包

- 回退到 skill：
  - 当 plugin 安装面不可用，或出现 `app unavailable`
  - 当你只需要其中的工作流能力，不需要插件外壳

- 特别注意：
  - 某些 plugin 是 app-backed 的，是否可安装取决于当前客户端、账号、产品面和服务端分发状态
  - plugin 可用不等于 skill 必须通过 plugin 才能用；很多能力可以直接走 skill + MCP
