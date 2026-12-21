---
title: "agentregistry 是 agent 制品目录——六类制品按 name 加 tag 版本化，并能部署到本地或 Kubernetes 运行时；和 Nacos、Kong、AWS Agent Registry、Agent 365 的区别在于目录之外还管部署"
id: agent-registry-c01
tags:
  - wiki
  - claim
---

### Claim: agentregistry 是 agent 制品目录——六类制品按 name 加 tag 版本化，并能部署到本地或 Kubernetes 运行时；和 Nacos、Kong、AWS Agent Registry、Agent 365 的区别在于目录之外还管部署
- **ID**：agent-registry-c01
- **关于**：[[agent-registry]]
- **来源**：[[agentregistry的定位与部署实践]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 六类：MCP server、agent、skill、prompt、plugin、model。部署路径不对称：v0.4.0 里只有本地运行时会自动配置 agentgateway 路由，Kubernetes 运行时只生成 kagent 资源，网关路由要自己写。
