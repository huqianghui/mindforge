---
title: "关系判断本身不是瓶颈——Check 亚毫秒到毫秒级，整次授权的大头在把请求翻译成关系问题的身份核实"
id: relationship-based-access-control-c06
tags:
  - wiki
  - claim
---

### Claim: 关系判断本身不是瓶颈——Check 亚毫秒到毫秒级，整次授权的大头在把请求翻译成关系问题的身份核实
- **ID**：relationship-based-access-control-c06
- **关于**：[[relationship-based-access-control]]
- **来源**：[[AKS-Agent-Runtime系列04补充：OpenFGA与关系型授权]]、[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-29
- **最近核实**：2026-11-15
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列04补充：OpenFGA与关系型授权]]｜步骤：删掉 granted 元组后下一次 Check 为 false，耗时 0.9 毫秒；整次授权大头在身份解析
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]

> 本机顺序调用：内存存储 Check p50 0.38 毫秒、p99 0.76；SQLite（单连接、WAL）p50 0.81、p99 1.16；ListObjects 与 Check 同量级。集群里 OpenFGA 一步约 2.5 毫秒（多出网络与服务认证），整次授权 p50 约 105 毫秒、其中约 62 毫秒是回查 Pod、ServiceAccount、会话与运行时状态。参考实现部署为单副本 + SQLite、OIDC 认证只放行控制器与授权决策方两个身份；挂掉则所有出站请求被拒，上生产要换 PostgreSQL / MySQL 并多副本（服务本身无状态）。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ad647992
