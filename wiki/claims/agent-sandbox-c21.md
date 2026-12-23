---
title: "agent-sandbox 的默认值与领取代价——池里有货 2.7 秒、被领空或 Claim 带 env 就冷启动 23~30 秒；默认网络策略封内网段与 169.254 但连带解析不了集群服务"
id: agent-sandbox-c21
tags:
  - wiki
  - claim
---

### Claim: agent-sandbox 的默认值与领取代价——池里有货 2.7 秒、被领空或 Claim 带 env 就冷启动 23~30 秒；默认网络策略封内网段与 169.254 但连带解析不了集群服务
- **ID**：agent-sandbox-c21
- **关于**：[[agent-sandbox]]
- **来源**：[[AKS-Agent-Runtime系列03补充：沙箱后端agent-sandbox与OpenSandbox]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-15
- **最近核实**：2026-11-15
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列03补充：沙箱后端agent-sandbox与OpenSandbox]]｜步骤：池里有货时领取约 2.7 秒，被领空后退化为冷启动

> 预热池 2 个沙箱 28 秒备好（含拉镜像与挂 Azure Disk）。Claim 不等补货、自己现建（29.7 秒）；env 要在 Pod 创建前写入，带 env 的 Claim 一律冷启动（23.4 秒，池里明明有现成的）。controller 生成 Pod 时不挂 SA token、建 headless Service、按模板生成共享 NetworkPolicy（入站只放 router，出站放公网封 10/8、172.16/12、192.168/16、169.254/16），并把 DNS 改为公网解析——集群内网关地址因此用不了，需改 Unmanaged 自写。API server 的 Service 后端是公网地址，网络上可达返回 401，挡住它的是"不挂 SA token"。删 Claim 连带删 Sandbox 与 PVC；shutdownTime + Delete 到期 4 秒内清理。AKS 实测。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ef3923c2
