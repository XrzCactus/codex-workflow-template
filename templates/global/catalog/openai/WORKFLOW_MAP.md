# OpenAI Capability Workflow Map

这个文档用于把“需求类型”映射到优先检索的 OpenAI `skill` 或 `plugin`。

## 使用方法

每次接到任务时，先判断需求属于哪一类，再从“优先入口”开始查。

## 一、知识管理与办公协作

### Notion 相关

优先入口：

1. `plugin: notion`
2. `skill: notion-knowledge-capture`
3. `skill: notion-research-documentation`
4. `skill: notion-spec-to-implementation`
5. `skill: notion-meeting-intelligence`

适用需求：

- 把内容写入 Notion
- 搜索 Notion 页面或数据库
- 把 spec 转任务
- 准备会议材料
- 做知识沉淀

### Linear 相关

优先入口：

1. `plugin: linear`
2. `skill: linear`

适用需求：

- 查 issue
- 建 issue
- 更新状态
- 把实现任务同步到 Linear

### 邮件与日历

优先入口：

- Gmail：`plugin: gmail`
- Outlook 邮件：`plugin: outlook-email`
- Google Calendar：`plugin: google-calendar`
- Outlook Calendar：`plugin: outlook-calendar`

适用需求：

- 读写邮件
- 草拟回复
- 整理日程
- 生成会议摘要或日程建议

### Slack / Teams / SharePoint

优先入口：

- Slack：`plugin: slack`
- Teams：`plugin: teams`
- SharePoint：`plugin: sharepoint`

适用需求：

- 协作上下文检索
- 文档协同
- 沟通内容定位

## 二、文档处理

### PDF

优先入口：

1. `skill: pdf`
2. `plugin` 不作为主入口

适用需求：

- 阅读 PDF
- 结构化提取
- 渲染校验
- 生成或修改 PDF

### DOCX

优先入口：

1. `skill: doc`

适用需求：

- Word 文档创建、编辑、格式保真修改

### 表格 / Excel / 数据表

优先入口：

1. `skill: spreadsheet`

适用需求：

- 参数表处理
- 公式分析
- 数据表结构整理

### PPTX / 幻灯片

优先入口：

1. `skill: slides`
2. 若目标是 Google Slides，再看 `plugin: google-drive`

适用需求：

- 新建或编辑演示文稿
- 从内容生成汇报页

## 三、前端、设计与多媒体

### Figma

优先入口：

1. `plugin: figma`
2. `skill: figma`
3. 其他 figma 子 skill 按任务细分使用

适用需求：

- 设计到代码
- 代码到设计
- 设计系统建设
- Code Connect

### Canva

优先入口：

1. `plugin: canva`

### 图像生成与编辑

优先入口：

1. `skill: imagegen`

### 截图

优先入口：

1. `skill: screenshot`

### 浏览器自动化 / UI 验证

优先入口：

1. `skill: playwright`
2. `skill: playwright-interactive`

## 四、开发辅助

### OpenAI 官方文档 / API 用法

优先入口：

1. `skill: openai-docs`

### GitHub 协作

优先入口：

1. `plugin: github`
2. `skill: gh-address-comments`
3. `skill: gh-fix-ci`

### 安全审查

优先入口：

1. `skill: security-best-practices`
2. `skill: security-ownership-map`
3. `skill: security-threat-model`

### Notebook / 实验记录

优先入口：

1. `skill: jupyter-notebook`

## 五、部署与平台

### Vercel

优先入口：

1. `plugin: vercel`
2. `skill: vercel-deploy`

### Netlify

优先入口：

1. `plugin: netlify`
2. `skill: netlify-deploy`

### Cloudflare

优先入口：

1. `plugin: cloudflare`
2. `skill: cloudflare-deploy`

### Render

优先入口：

1. `skill: render-deploy`

## 六、观测与运维

### Sentry

优先入口：

1. `plugin: sentry`
2. `skill: sentry`

## 七、构建类插件

### Web 应用开发全链路

优先入口：

1. `plugin: build-web-apps`
2. 需要单点前端能力时再回到 `skill: frontend-skill`

### iOS 应用开发

优先入口：

1. `plugin: build-ios-apps`

### Android 应用测试

优先入口：

1. `plugin: test-android-apps`

### 游戏开发

优先入口：

1. `plugin: game-studio`
2. `skill: develop-web-game`

## 八、默认决策规则

- 如果需求依赖第三方平台连接，先查 plugin
- 如果需求是纯任务方法论，先查 skill
- 如果 plugin 安装面报错，但底层能力可用，则继续工作，不阻塞在安装 UI
- 如果同一类需求连续多次出现，应把对应入口补充回索引文档
