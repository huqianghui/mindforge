---
title: "在 AKS 上把 agentregistry、kagent、agentgateway 接到一起有版本锁——kagent 要钉在 0.10.7、controller 端口改到 80，部署状态一直停在 Progressing，Model 只接受 bedrock"
id: agent-registry-c03
tags:
  - wiki
  - claim
---

### Claim: 在 AKS 上把 agentregistry、kagent、agentgateway 接到一起有版本锁——kagent 要钉在 0.10.7、controller 端口改到 80，部署状态一直停在 Progressing，Model 只接受 bedrock
- **ID**：agent-registry-c03
- **关于**：[[agent-registry]]
- **来源**：[[agentregistry的定位与部署实践]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **最近核实**：2026-11-25
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-25｜支持｜[[agentregistry的定位与部署实践]]｜步骤：在 AKS 上部署 agentregistry、kagent、agentgateway 并串联

> 这是 v0.4.0 时的实测状态，kagent 1.x 的 CRD 与之不兼容；属于会随版本变化的事实，复核时以新版本为准。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.6→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0af288fc
