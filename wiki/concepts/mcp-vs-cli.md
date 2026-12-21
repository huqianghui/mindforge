---
title: "MCP vs CLI"
created: "2026-04-13"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - mcp
  - cli
  - tool-integration
aliases:
  - "MCP vs CLI"
related:
  - "[[model-context-protocol]]"
  - "[[context-engineering]]"
  - "[[opencli]]"
  - "[[rtk-token-compression]]"
  - "[[a2a-protocol]]"
  - "[[ag-ui-protocol]]"
  - "[[a2ui-protocol]]"
---

# MCP vs CLI

## 摘要

MCP 和 CLI 是 AI Agent 工具集成的两条路线。MCP 的优势是跨应用通用性和动态工具发现，但存在严重的 context 膨胀问题（70+ 工具消耗 15,000-25,000 tokens）。CLI 利用 model 预训练知识，token 效率极高，但缺乏协议级标准化。社区出现了"抛弃 MCP、回归 CLI"的趋势，但两者应共存互补。

## Claims

### Claim: MCP 曾有严重的 context 膨胀问题，tool search 延迟加载已大幅缓解
- **ID**：mcp-vs-cli-c01
- **来源**：[[MCP-vs-CLI：重新审视MCP]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：Claude Code MCP tool search 文档 https://code.claude.com/docs/en/agent-sdk/tool-search ；Claude Platform manage tool context https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context

> **现行结论（2026-11-07 修订）**：Claude Code 现默认延迟加载 MCP 工具定义（工具总量达上下文 10% 触发，可用 ENABLE_TOOL_SEARCH 调节），膨胀问题已大幅缓解。正文改为「早期（2026 年 1 月前）严重，现已有 tool search 缓解」，15-25k token 数字标注为旧数据
>
> 以下为原记录：
> 每个 MCP Server 在每次推理调用时通过 tools/list 注入所有工具定义。70+ 工具消耗 15,000-25,000 tokens，占 context window 10%+。

### Claim: CLI 方式 token 效率极高
- **ID**：mcp-vs-cli-c02
- **来源**：[[MCP-vs-CLI：重新审视MCP]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-22
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-22 确认——依据：[Connect Claude Code to tools via MCP](https://docs.anthropic.com/en/docs/claude-code/mcp)：tool search 默认延迟加载 MCP 工具定义，CLI 单 Bash 工具的省 token 优势仍在但差距缩小

> 只需单个 Bash tool 定义，model 利用预训练知识理解命令行工具。

### Claim: 社区出现"回归 CLI"趋势
- **ID**：mcp-vs-cli-c03
- **来源**：[[MCP-vs-CLI：重新审视MCP]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：社区趋势描述；Context7 官方也同时提供 CLI+Skills 与 MCP 两种模式 https://github.com/upstash/context7，与「共存」方向一致

> 驱动因素：MCP 的运维复杂度（额外 server 进程、调试困难、第三方信任需求）。

### Claim: MCP 与 CLI 应共存互补
- **ID**：mcp-vs-cli-c04
- **来源**：[[MCP-vs-CLI：重新审视MCP]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Context7 同时提供 CLI+Skills 与 MCP 两种模式 https://github.com/upstash/context7；Claude Code 官方 plugin 同时打包 skills 与 MCP Claude Code 官方文档 Plugins https://code.claude.com/docs/en/plugins

> MCP 的优势是跨应用通用性和动态工具发现；CLI 的优势是成熟 Unix 生态、零协议开销、直接进程调用。选择不是二元的。

### Claim: Azure Skills 是 MCP/CLI 共存互补的最佳实战案例
- **ID**：mcp-vs-cli-c05
- **来源**：[[Azure-Copilot生态：Skills、MCP与Agents的协作]]
- **首次出现**：2026-05-14
- **最近更新**：2026-11-22
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-22 确认——依据：[microsoft/azure-skills](https://github.com/microsoft/azure-skills)：官方插件把 skills（何时用哪条 Azure 工作流）与 Azure MCP（操作在线资源）打包，部署依赖 az / azd CLI

> Azure Skills 在剧本中预编排了 MCP/CLI 分工：关键专有 API（AppLens 诊断、Resource Health）走 MCP，常见成熟命令（azd up、terraform apply、kubectl）走 CLI。选择标准：模型是否熟悉 + CLI 有无等价命令 + 操作复杂度 + 安全敏感度。MCP 用上下文空间换取调用精确度；CLI 用模型内置知识换取上下文节省。

### Claim: WebMCP 把工具集成的选型从 MCP/CLI 二元扩展为三层——自家页面场景的最优解
- **ID**：mcp-vs-cli-c06
- **来源**：[[Computer-Use与Browser-Use系列四：产品化]]
- **首次出现**：2026-08-29
- **最近更新**：2026-11-22
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-22 确认——依据：[WebMCP 规范草案](https://webmachinelearning.github.io/webmcp) 与 [Chrome Imperative API](https://developer.chrome.com/docs/ai/webmcp/imperative-api)：`document.modelContext.registerTool` 注册页面工具；Chrome 侧仍标实验特性，置信度不升

> 浏览器操作产品化引入第三层：**WebMCP site tools**——页面顶层 JS 里 `document.modelContext.registerTool()` 把页面能力直接声明为 agent 工具（带 readOnlyHint/untrustedContentHint 注解），agent 不再猜 DOM、不点坐标，直接调业务语义工具。三层分工：Extension 解决"进入用户正在看的页面"（登录态）、Plugin+MCP 解决"安全稳定做业务"（页面没开也能跑）、WebMCP 解决"当前页面告诉 agent 自己能做什么"（工具随页面关闭失效）。选型判据从"MCP 上下文换精度 vs CLI 内置知识换节省"扩展为按运行位置分层：操作自家页面 → WebMCP 优先；后台任务 → MCP+API；第三方站点 → Extension/浏览器控制兜底。OpenAI 开发者文档站已实测暴露 search/lookup/navigate site tools——生产级 WebMCP 已存在。

### Claim: MCP 的非典型用法——同一产品内部 CLI↔native helper 的解耦协议
- **ID**：mcp-vs-cli-c07
- **来源**：[[Codex-Desktop系列04：Computer-Use藏身之处]]
- **首次出现**：2026-09-05
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：作者对 Codex Desktop 的拆解观察，来自系列实测；库内无后续修订 wiki/concepts/mcp-vs-cli.md

> Codex Desktop 的 Computer Use 调用链（bundled CLI → computer-use plugin → **MCP** → SkyComputerUseClient/Service → macOS Accessibility；2026-11 起入口换成 unified-computer-use 插件的 `cua_repl` MCP server，见 [[computer-use]] 分发链一条的修订）展示了 MCP 的第三种角色：既不是"跨应用接第三方工具"、也不是与 CLI 对垒的外部工具接入路线，而是**同一产品内部两个第一方组件之间的进程间解耦协议**——plugin 的 `.mcp.json` 把 MCP server 的 command 直接指向同一 App bundle 里的 native 可执行文件。对选型框架的含义：MCP 的协议价值不只在开放生态互操作，也在"把平台专有 runtime（受签名、TCC 权限、进程树绑定的 native 能力）与可开源的 agent 引擎干净分层"——CLI 一侧保持开源与可移植，重能力收进专有 helper，两者之间只剩一个标准协议界面。

### Claim: MCP 不贡献效率只贡献连接——效率来自它背后的应用 API；运行方式与分发方式是两个层面
- **ID**：mcp-vs-cli-c08
- **来源**：[[Blender系列02：操作入口与官方MCP安装]]
- **首次出现**：2026-09-07
- **最近更新**：2026-11-29
- **置信度**：0.75（本机安装实录 + 官方手册核对）
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-29 确认——依据：Blender 官方仓库 [lab/blender_mcp](https://projects.blender.org/lab/blender_mcp) README："MCP Client ⇐ MCP/stdio ⇒ blender-mcp ⇐ TCP socket ⇒ Blender Add-on"，MCP Server 是 `mcp/blmcp/` 下的 Python 包、入口 `blender-mcp`，add-on 偏好面板配置 host / port——"MCP 只是连接、两段不同通信、运行方式与分发方式分开"均成立

> Blender 官方 MCP 安装实录给"MCP=连接层"的角色定位提供了 DCC 域强实证。**"MCP 比 Computer Use 高效"这个说法成立，但效率来自它背后能直接调用的 Blender API**（一次提交批量操作、读取对象数据、接收错误信息——纯界面操作做不到），MCP 本身只是连接协议；接入 MCP 也不会缩短渲染或模拟时间（那由应用设置与硬件决定）。MCP 的真实增量是把 API 路径接到"正在打开的场景"上——保留选中对象和编辑状态的对话式连续修改，这是一次性后台脚本给不了的。配套厘清两个常混层面：**"本地进程"说的是运行方式、"npm 包"说的是分发与安装方式**——npm 装的 MCP Server 启动后通常也是本地进程；MCP 只规定客户端与服务端如何通信，不规定实现语言与包仓库（官方 Blender MCP 是 Python 项目 + uv 启动）。且一条链路可以是两段不同通信：Codex↔MCP Server 走 MCP/STDIO，MCP Server↔Blender Add-on 走本机 TCP（端口 9876 是扩展桥接端口，不是供客户端填写的 HTTP MCP 地址）。与"同产品内解耦协议"Claim 同族——都是把 MCP 从"能力来源"还原为"连接协议"的角色澄清。

## 冲突与演进

- 2026-08-30：注入 WebMCP 三层选型 Claim（Computer Use 系列四），页面由全 stale 注入 active 新证据；4 月的 MCP/CLI 二元对比 Claims 维持 stale，其结论被三层框架包含而非推翻。
- 2026-09-06：注入"MCP 作同产品内解耦协议"Claim（Codex Desktop 系列04）——MCP 角色谱系从"外部工具接入"扩展出"产品内部组件分层"一档。
- 2026-09-12：注入"MCP 不贡献效率只贡献连接"Claim（Blender 系列02）——效率归因与运行/分发两层面辨析，DCC 域回填。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 3、确认 3
- 2026-11-22：loop-revalidate（Loop⑥）复核——确认 3
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 1 条
- 2026-11-29：/loop-revalidate（Loop⑥）——确认 1（MCP 只贡献连接，Blender 官方仓库 README 佐证）

## 关联概念

- [[model-context-protocol]] — `extends` MCP 本身的定义与 runtime 落点
- [[context-engineering]] — `part-of` MCP 是 Context Engineering 的工具接入层
- [[opencli]] — `contrasts` OpenCLI 为 CLI 路线提供标准化接口描述
- [[rtk-token-compression]] — `contrasts` RTK 选择 CLI 代理而非 MCP 协议，体现两条工具集成路线的不同取舍
- [[a2a-protocol]] — `contrasts` MCP 管 Agent↔工具，A2A 管 Agent↔Agent；两者可嵌套（被委派的 Agent 内部用 MCP 调工具）
- [[ag-ui-protocol]] — `contrasts` MCP 解决 Agent 向下的工具集成，AG-UI 解决向上的 UI 集成——同为协议路线但方向相反
- [[a2ui-protocol]] — `contrasts` MCP 只交付经授权的业务数据、不决定 UI，A2UI 只描述界面、不取数

## 来源日记

- [[MCP-vs-CLI：重新审视MCP]] — MCP 与 CLI 对比分析
- [[Azure-Copilot生态：Skills、MCP与Agents的协作]] — Azure Skills 的 MCP/CLI 分工实证
- [[Codex-Desktop系列04：Computer-Use藏身之处]] — MCP 作同产品内 CLI↔native helper 解耦协议的非典型用法
- [[Blender系列02：操作入口与官方MCP安装]] — MCP 效率归因辨析与运行/分发两层面
