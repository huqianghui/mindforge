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
- **关于关系**：[[ai-gateway]] `uses` [[agent-registry]]
- **来源**：[[agentregistry的定位与部署实践]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **最近核实**：2026-11-25
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-25｜支持｜[[agentregistry的定位与部署实践]]｜步骤：开源版 agentregistry 部署后无认证直接可读写

> 因此它在 AKS 上的定位是网关后面的内部目录，对外的访问控制交给 agentgateway，与 [[ai-gateway]] 里"注册中心不在数据路径"的判断一致。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 adb41617
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→agent-registry `uses` ai-gateway｜不变｜边 Claim 归位：论断说明 [[agent-registry]] `uses` [[ai-gateway]]（2026-12-25 用户确认按预判写回）｜校验 db3a368e
- 2026-12-25 13:39｜/edge-claims｜关于关系 agent-registry `uses` ai-gateway→ai-gateway `uses` agent-registry｜不变｜边 Claim 归位：方向按用户确认改为 ai-gateway uses agent-registry｜校验 eb7b1d06
