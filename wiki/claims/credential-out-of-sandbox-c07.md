---
title: "沙箱里的 agent 默认连委托连接的存储都碰不到——broker 只在\"不在沙箱\"或\"开了沙箱委托连接集成\"时被授权，报错看起来像配置坏了"
id: credential-out-of-sandbox-c07
tags:
  - wiki
  - claim
---

### Claim: 沙箱里的 agent 默认连委托连接的存储都碰不到——broker 只在"不在沙箱"或"开了沙箱委托连接集成"时被授权，报错看起来像配置坏了
- **ID**：credential-out-of-sandbox-c07
- **关于**：[[credential-out-of-sandbox]]
- **来源**：[[AKS-Agent-Runtime系列14：让PoC能交给别人部署]]
- **首次出现**：2026-11-21
- **最近更新**：2026-11-23
- **置信度**：0.65
- **状态**：active
- **证据类型**：实测经验

> 常驻 runtime 里，委托连接（agent 代表用户访问 Microsoft 服务）的凭据存在 agent 命名空间，由平台的 agent-broker 读写。operator 只在两种情况下给 broker 授权：agent 不在沙箱里跑，或者在沙箱里跑但开启了沙箱委托连接集成。内置管理员 agent 不在沙箱里所以正常；跑在 Kata 沙箱里的演示 agent 工作区 Identities 一栏显示 "Binding storage is unavailable"，因为那个集成默认关闭。这是"凭据不进沙箱"的默认落在产品上的样子：沙箱 agent 要用委托连接，必须显式打开一条额外集成（还需要额外的平台登记，委托连接本身还要租户管理员同意）。没打开时的报错看起来像存储坏了，所以要写进使用说明的已知限制并写明原因。
