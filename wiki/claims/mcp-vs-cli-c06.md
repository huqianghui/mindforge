---
title: "WebMCP 把工具集成的选型从 MCP/CLI 二元扩展为三层——自家页面场景的最优解"
id: mcp-vs-cli-c06
tags:
  - wiki
  - claim
---

### Claim: WebMCP 把工具集成的选型从 MCP/CLI 二元扩展为三层——自家页面场景的最优解
- **ID**：mcp-vs-cli-c06
- **关于**：[[mcp-vs-cli]]、[[model-context-protocol]]
- **关于关系**：[[mcp-vs-cli]] `extends` [[model-context-protocol]]
- **来源**：[[Computer-Use与Browser-Use系列04：产品化]]
- **首次出现**：2026-08-29
- **最近更新**：2026-11-22
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-22 确认——依据：[WebMCP 规范草案](https://webmachinelearning.github.io/webmcp) 与 [Chrome Imperative API](https://developer.chrome.com/docs/ai/webmcp/imperative-api)：`document.modelContext.registerTool` 注册页面工具；Chrome 侧仍标实验特性，置信度不升

> 浏览器操作产品化引入第三层：**WebMCP site tools**——页面顶层 JS 里 `document.modelContext.registerTool()` 把页面能力直接声明为 agent 工具（带 readOnlyHint/untrustedContentHint 注解），agent 不再猜 DOM、不点坐标，直接调业务语义工具。三层分工：Extension 解决"进入用户正在看的页面"（登录态）、Plugin+MCP 解决"安全稳定做业务"（页面没开也能跑）、WebMCP 解决"当前页面告诉 agent 自己能做什么"（工具随页面关闭失效）。选型判据从"MCP 上下文换精度 vs CLI 内置知识换节省"扩展为按运行位置分层：操作自家页面 → WebMCP 优先；后台任务 → MCP+API；第三方站点 → Extension/浏览器控制兜底。OpenAI 开发者文档站已实测暴露 search/lookup/navigate site tools——生产级 WebMCP 已存在。
