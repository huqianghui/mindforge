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
- **关于关系**：[[mcp-vs-cli]] `part-of` [[model-context-protocol]]
- **来源**：[[Computer-Use与Browser-Use系列04：产品化]]
- **首次出现**：2026-08-29
- **最近更新**：2026-11-22
- **最近核实**：2026-11-22
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-29｜支持｜[[Computer-Use与Browser-Use系列04：产品化]]
  - 规范｜2026-11-22｜支持｜[WebMCP 规范草案](https://webmachinelearning.github.io/webmcp)｜规范草案
  - 第三方文章｜2026-11-22｜支持｜[Chrome Imperative API](https://developer.chrome.com/docs/ai/webmcp/imperative-api)
- **复核**：2026-11-22 确认——依据：[WebMCP 规范草案](https://webmachinelearning.github.io/webmcp) 与 [Chrome Imperative API](https://developer.chrome.com/docs/ai/webmcp/imperative-api)：`document.modelContext.registerTool` 注册页面工具；Chrome 侧仍标实验特性，置信度不升

> 浏览器操作产品化引入第三层：**WebMCP site tools**——页面顶层 JS 里 `document.modelContext.registerTool()` 把页面能力直接声明为 agent 工具（带 readOnlyHint/untrustedContentHint 注解），agent 不再猜 DOM、不点坐标，直接调业务语义工具。三层分工：Extension 解决"进入用户正在看的页面"（登录态）、Plugin+MCP 解决"安全稳定做业务"（页面没开也能跑）、WebMCP 解决"当前页面告诉 agent 自己能做什么"（工具随页面关闭失效）。选型判据从"MCP 上下文换精度 vs CLI 内置知识换节省"扩展为按运行位置分层：操作自家页面 → WebMCP 优先；后台任务 → MCP+API；第三方站点 → Extension/浏览器控制兜底。OpenAI 开发者文档站已实测暴露 search/lookup/navigate site tools——生产级 WebMCP 已存在。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、规范/支持、第三方文章/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d9d17b4f
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 mcp-vs-cli `extends` model-context-prot…→mcp-vs-cli `part-of` model-context-prot…｜不变｜关系类型按用户裁决改写：mcp-vs-cli extends model-context-protocol｜校验 5af6d58c
