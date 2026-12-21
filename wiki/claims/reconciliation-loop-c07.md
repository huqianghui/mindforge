---
title: "不是所有输入都在调和范围里——operator 只在启动时读的配置，改了也不会生效，要靠重启触发重新生成"
id: reconciliation-loop-c07
tags:
  - wiki
  - claim
---

### Claim: 不是所有输入都在调和范围里——operator 只在启动时读的配置，改了也不会生效，要靠重启触发重新生成
- **ID**：reconciliation-loop-c07
- **关于**：[[reconciliation-loop]]
- **来源**：[[AKS-Agent-Runtime系列14：让PoC能交给别人部署]]
- **首次出现**：2026-11-21
- **最近更新**：2026-11-23
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验

> 常驻 runtime 的 operator 按平台命名空间里的一份平台登记（运行时能力与网络拓扑）给每个 agent 生成 CiliumNetworkPolicy，但它只在启动时读这份登记。补上桌面端口 6080 后只更新 ConfigMap，等了一阵网络策略纹丝不动；重启 operator 后不到半分钟，6080 进入白名单。调和循环只对它 watch 的对象生效，启动时读一次的配置属于循环外的输入，所以部署脚本要在登记内容变化时主动重启 operator。判断一个配置改了会不会生效，先问控制器是 watch 它还是只在启动时读它。
