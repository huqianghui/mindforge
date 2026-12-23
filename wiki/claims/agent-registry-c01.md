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
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-25｜支持｜[[agentregistry的定位与部署实践]]

> 六类：MCP server、agent、skill、prompt、plugin、model。部署路径不对称：v0.4.0 里只有本地运行时会自动配置 agentgateway 路由，Kubernetes 运行时只生成 kagent 资源，网关路由要自己写。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e1e4039d
