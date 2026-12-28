---
title: "MCP 定义三种原语、分属三个控制者——tools 由模型决定调用、resources 由应用或用户附加、prompts 由用户主动触发；三种都由 server 暴露，Host 负责把它们接进会话并管安全"
id: model-context-protocol-c01
tags:
  - wiki
  - claim
---

### Claim: MCP 定义三种原语、分属三个控制者——tools 由模型决定调用、resources 由应用或用户附加、prompts 由用户主动触发；三种都由 server 暴露，Host 负责把它们接进会话并管安全
- **ID**：model-context-protocol-c01
- **关于**：[[model-context-protocol]]
- **来源**：[[03-Model-Context-Protocol]]
- **首次出现**：2025-08-17
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2025-08-17｜支持｜[[03-Model-Context-Protocol]]
  - 规范｜2025-08-17｜支持｜[Model Context Protocol Specification](https://modelcontextprotocol.io/specification)｜tools / resources / prompts 三种原语
  - 规范｜2026-12-28｜支持｜[MCP Spec 2026-07-28 Server Features](https://modelcontextprotocol.io/specification/2026-07-28/server/index.md)｜Prompts 用户控制、Resources 应用控制、Tools 模型控制
  - 规范｜2026-12-28｜限定｜[MCP Key Changes 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md)｜去掉协议级会话与 initialize 握手，协议改为无状态，每个请求自带版本与能力
  - 规范｜2026-12-28｜限定｜[MCP Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization.md)｜规范含可选的 OAuth 2.1 授权章节，不是"不定义授权模型"
- **复核**：2026-12-28 修订——依据：[MCP Spec 2026-07-28 Server Features](https://modelcontextprotocol.io/specification/2026-07-28/server/index.md)、[MCP Key Changes 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md)、[MCP Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization.md)

> Tools 是可执行函数，server 列出名称、描述与参数，模型在推理中自己决定是否调用；Resources 是上下文数据，通常只读，由应用或用户挂到会话上（如附加一个文件、数据库 schema）；Prompts 是预定义模板，通常以斜杠命令或菜单出现，由用户发起。三个控制者的区分决定了安全边界在哪：只有 tools 是模型能自己触发的动作，所以授权与审计要集中在 tool 调用上。每个 client 与一个 server 一一对应；2025-11-25 及之前的规范里这是有状态连接、能力在初始化握手时协商，2026-07-28 版改成无状态协议，每个请求自带版本与能力，不再有协议级会话——但 stdio 子进程、服务端自己持有的状态仍然存在，网关与沙箱暂停时仍会成为约束（见下两条）。规范只把授权作为可选部分（基于 OAuth 2.1，MCP server 当资源服务器），授权与审计的落点仍要自己设计。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、规范/支持｜等级 （无）→可用；置信度 0.8→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f63e9d69
- 2026-12-28 16:40｜/revalidate｜最近更新 2026-11-16→2026-12-28；复核 （无）→2026-12-28 修订——依据：[MCP Spec 2026-07-28 …；新增证据 规范/支持、规范/限定、规范/限定；引文改写｜状态 stale→active｜修订：三原语与三种控制者在当前规范 2026-07-28 与上一版 2025-11-25 都原样成立；但正文后半"一对一有状态连接、连接建立时协商能力、协议不定义授权模型"已过时——当前规范是无状态协议（去掉 initialize 握手与会话），并含可选的 OAuth 2.1 授权章节。｜校验 88ac6b95
