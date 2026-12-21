---
title: "网关路由层的静态 provider 只能做只读——写操作和 Git smart-HTTP 要由懂协议的 provider 服务当执行点，再调同一个授权决策点"
id: agent-sandbox-c16
tags:
  - wiki
  - claim
---

### Claim: 网关路由层的静态 provider 只能做只读——写操作和 Git smart-HTTP 要由懂协议的 provider 服务当执行点，再调同一个授权决策点
- **ID**：agent-sandbox-c16
- **关于**：[[agent-sandbox]]
- **来源**：[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
- **首次出现**：2026-11-11
- **最近更新**：2026-11-29
- **置信度**：0.75
- **状态**：active

> 静态 provider 所有判断在网关路由里完成，配置校验只允许 GET / HEAD；一个动作对应一条路径前缀、只映射一个资源，两个仓库分开授权就得定义两个动作。Git smart-HTTP 取数据那一步本身是 POST，静态路由做不了 clone；也表达不了"PR 目标分支必须是 main"。写操作改由 provider 服务解析请求、算出资源与动作、调同一决策点，再用本地策略判一次，凭据由它自己持有；网关只做粗粒度路由与身份传递，授权逻辑仍只在决策点一处。
