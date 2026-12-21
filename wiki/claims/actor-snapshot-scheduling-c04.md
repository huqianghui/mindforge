---
title: "恢复时出站白名单按应用当前权限重新下发——撤销对暂停会话在恢复那一刻生效；而带内存的快照会把暂停时的凭据与身份一起冻住"
id: actor-snapshot-scheduling-c04
tags:
  - wiki
  - claim
---

### Claim: 恢复时出站白名单按应用当前权限重新下发——撤销对暂停会话在恢复那一刻生效；而带内存的快照会把暂停时的凭据与身份一起冻住
- **ID**：actor-snapshot-scheduling-c04
- **关于**：[[actor-snapshot-scheduling]]、[[credential-out-of-sandbox]]
- **关于关系**：[[actor-snapshot-scheduling]] `constrains` [[credential-out-of-sandbox]]
- **来源**：[[AKS-Agent-Runtime系列05：会话生命周期与回收]]、[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]、[[Agent基础设施系列03：kagent与Agent-Substrate]]
- **首次出现**：2026-11-12
- **最近更新**：2026-11-29
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列05：会话生命周期与回收]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 运行中的会话撤销批准约 1.2 秒生效（授权层逐请求重判）；暂停的会话恢复时下发的就已是撤销之后的白名单，不是暂停时那一份。反面例子：OpenSandbox Credential Vault 只在 sidecar 内存，暂停后恢复为空，必须显式重新注入；Agent Substrate golden snapshot 冻结了环境变量里的身份。共同规律：凡是快照里的东西都是"暂停那一刻"的，权限、凭据、身份要在恢复时从沙箱外重新取，不能依赖快照里留下的值——这也是 [[credential-out-of-sandbox]] 让凭据始终留在外面的又一个理由。
