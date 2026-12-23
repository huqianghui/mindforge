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
- **最近更新**：2026-11-16
- **最近核实**：2025-08-17
- **等级**：可用
- **置信度**：0.75
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2025-08-17｜支持｜[[03-Model-Context-Protocol]]
  - 规范｜2025-08-17｜支持｜[Model Context Protocol Specification](https://modelcontextprotocol.io/specification)｜tools / resources / prompts 三种原语

> Tools 是可执行函数，server 列出名称、描述与参数，模型在推理中自己决定是否调用；Resources 是上下文数据，通常只读，由应用或用户挂到会话上（如附加一个文件、数据库 schema）；Prompts 是预定义模板，通常以斜杠命令或菜单出现，由用户发起。三个控制者的区分决定了安全边界在哪：只有 tools 是模型能自己触发的动作，所以授权与审计要集中在 tool 调用上。Client 与 server 是一对一的有状态连接，能力在连接建立时协商——这一点在网关与沙箱暂停时都会成为约束（见下两条）。协议本身只定义连接与消息，不定义授权模型。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、规范/支持｜等级 （无）→可用；置信度 0.8→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f63e9d69
