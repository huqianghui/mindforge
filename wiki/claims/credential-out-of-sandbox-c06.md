---
title: "出口限制要有兜底——请求级的出站策略漏带一次就等于没有；沙箱命名空间要有一条封 169.254.0.0/16 的兜底策略，或在节点上限制元数据访问"
id: credential-out-of-sandbox-c06
tags:
  - wiki
  - claim
---

### Claim: 出口限制要有兜底——请求级的出站策略漏带一次就等于没有；沙箱命名空间要有一条封 169.254.0.0/16 的兜底策略，或在节点上限制元数据访问
- **ID**：credential-out-of-sandbox-c06
- **关于**：[[credential-out-of-sandbox]]
- **来源**：[[AKS-Agent-Runtime系列03补充：沙箱后端agent-sandbox与OpenSandbox]]、[[AKS-Agent-Runtime系列11：Kubernetes原生机制管不到什么]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-15
- **置信度**：0.8
- **状态**：active

> OpenSandbox 只有建沙箱时带了出站策略才加 egress 边车（按域名放行、NET_ADMIN 只给边车），不带就完全不受限，连节点元数据地址都可达；叠加到 agent-sandbox 时绕过了模板，模板生成的网络策略也一并没有。agent-sandbox 默认模板封了 169.254/16，但改成 Unmanaged 自写策略后要自己记得封。兜底：命名空间级 NetworkPolicy，或 AKS 的 IMDS restriction（预览，挡住所有非 hostNetwork Pod，开启后要重做节点镜像）；快照镜像不要和业务镜像放在节点身份能拉的同一个注册表。AKS 实测。
