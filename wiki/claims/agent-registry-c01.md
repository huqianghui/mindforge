---
title: "agentregistry 是 agent 制品目录——六类制品按 name 加 tag 版本化，部署经运行时适配器（Kagent 等）完成；和 Nacos、Kong、AWS Agent Registry、Agent 365 的区别在于目录之外还管部署"
id: agent-registry-c01
tags:
  - wiki
  - claim
---

### Claim: agentregistry 是 agent 制品目录——六类制品按 name 加 tag 版本化，部署经运行时适配器（Kagent 等）完成；和 Nacos、Kong、AWS Agent Registry、Agent 365 的区别在于目录之外还管部署
- **ID**：agent-registry-c01
- **关于**：[[agent-registry]]
- **来源**：[[agentregistry的定位与部署实践]]
- **首次出现**：2026-11-25
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-25｜支持｜[[agentregistry的定位与部署实践]]
  - 官方文档｜2026-12-28｜支持｜[agentregistry docs/declarative-cli.md v0.5.0](https://github.com/agentregistry-dev/agentregistry/blob/v0.5.0/docs/declarative-cli.md)｜Agent、Model、MCP server、skill、prompt 等是带 tag 的制品，不写 tag 时用 latest
  - 官方文档｜2026-12-28｜限定｜[agentregistry v0.5.0 Release](https://github.com/agentregistry-dev/agentregistry/releases/tag/v0.5.0)｜v0.5.0 移除本地部署适配器与旧 Kubernetes 运行时，新增 Kagent 部署适配器与 Foundry/Copilot Studio 发现
- **复核**：2026-12-28 修订——依据：[agentregistry docs/declarative-cli.md v0.5.0](https://github.com/agentregistry-dev/agentregistry/blob/v0.5.0/docs/declarative-cli.md)、[agentregistry v0.5.0 Release](https://github.com/agentregistry-dev/agentregistry/releases/tag/v0.5.0)

> **原论断**：agentregistry 是 agent 制品目录——六类制品按 name 加 tag 版本化，并能部署到本地或 Kubernetes 运行时；和 Nacos、Kong、AWS Agent Registry、Agent 365 的区别在于目录之外还管部署
>
> **修订说明（2026-12-28 修订）**：原来说它能部署到本地或 Kubernetes 运行时；v0.5.0 删除了这两个内置运行时，部署能力转为可插拔的运行时适配器。
>
> 以下为原记录：
>
> 六类：MCP server、agent、skill、prompt、plugin、model。部署路径不对称：v0.4.0 里只有本地运行时会自动配置 agentgateway 路由，Kubernetes 运行时只生成 kagent 资源，网关路由要自己写；v0.5.0（2026-12-08）已删除内置的本地部署适配器和旧 Kubernetes 运行时，部署改由运行时适配器承担（Kagent 部署适配器，另有 Microsoft Foundry 与 Copilot Studio 的 agent 发现），本条所述不对称是 v0.4.0 的情形。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e1e4039d
- 2026-12-28 16:40｜/revalidate｜论断 agentregistry 是 agent 制品目录——六类制品按 name …→agentregistry 是 agent 制品目录——六类制品按 name …；最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[agentregistry docs/d…；新增证据 官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：六类制品（Agent、MCPServer、Model、Plugin、Prompt、Skill）按 name+tag 版本化在 v0.5.0（2026-12-08）仍成立；但部署路径已变——v0.5.0 删除了内置的本地部署适配器和旧 Kubernetes 运行时，部署改走运行时适配器（Kagent 部署适配器、Microsoft Foundry / Copilot Studio 发现），"v0.4.0 本地自动配网关、Kubernetes 只生成 kagent 资源"已是旧版行为。｜校验 40ffc598
