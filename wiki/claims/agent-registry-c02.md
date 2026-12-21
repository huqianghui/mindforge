---
title: "开源版 agentregistry 没有认证和授权，什么都放行——只能藏在网关后面"
id: agent-registry-c02
tags:
  - wiki
  - claim
---

### Claim: 开源版 agentregistry 没有认证和授权，什么都放行——只能藏在网关后面
- **ID**：agent-registry-c02
- **关于**：[[agent-registry]]、[[ai-gateway]]
- **来源**：[[agentregistry的定位与部署实践]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 因此它在 AKS 上的定位是网关后面的内部目录，对外的访问控制交给 agentgateway，与 [[ai-gateway]] 里"注册中心不在数据路径"的判断一致。
