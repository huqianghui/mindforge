---
title: "四个协议都只管连接与格式、不管授权——A2A 卡片只写怎么认证、A2UI 回传的数据不可信、MCP 工具要在网关上按工具授权；\"能连上\"\"能看到\"\"能渲染\"都不等于\"能做\""
id: agent-protocol-stack-c03
tags:
  - wiki
  - claim
---

### Claim: 四个协议都只管连接与格式、不管授权——A2A 卡片只写怎么认证、A2UI 回传的数据不可信、MCP 工具要在网关上按工具授权；"能连上""能看到""能渲染"都不等于"能做"
- **ID**：agent-protocol-stack-c03
- **关于**：[[agent-protocol-stack]]、[[relationship-based-access-control]]、[[a2a-protocol]]、[[a2ui-protocol]]、[[model-context-protocol]]
- **关于关系**：[[agent-protocol-stack]] `constrains` [[relationship-based-access-control]]
- **来源**：[[a2a-protocol]]、[[a2ui-protocol]]、[[ai-gateway]]、[[relationship-based-access-control]]
- **首次出现**：2026-11-16
- **最近更新**：2026-11-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-16｜支持｜[[a2a-protocol]]
  - 推断｜2026-11-16｜支持｜[[a2ui-protocol]]
  - 推断｜2026-11-16｜支持｜[[ai-gateway]]
  - 推断｜2026-11-16｜支持｜[[relationship-based-access-control]]

> A2A：能被发现不等于能被调用，卡片里的 securitySchemes 只说怎么认证，能不能调要过被调用方 owner 的批准，撤销后卡片照样可见。A2UI：展示不等于授权，UI 的 Data Model 不是业务数据的权威来源，客户端回传的数据不可信，真正的业务操作由后端服务执行并授权。MCP：协议不定义授权，网关按 `mcp.tool.target` / `mcp.tool.name` 授权后 tools/list 才只露出允许的工具。AG-UI 只传事件。所以 agent platform 的授权模型（三方交集、逐请求判断）必须放在协议之外，[[relationship-based-access-control]] 与出站网关是那个位置；多跳 A2A 委托里身份只在传输层、每一跳只认直接调用方，是本库尚未覆盖的下一步（见 2026-11-16 知识差距报告）。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 138adea5
