---
title: "Hosted Agents 已包了自建 agent runtime 里最费劲的几块——每会话 VM 沙箱、空闲释放与带状态恢复、会话与对话分开、部署即建 agent identity、按用户隔离会话"
id: foundry-agent-service-c06
tags:
  - wiki
  - claim
---

### Claim: Hosted Agents 已包了自建 agent runtime 里最费劲的几块——每会话 VM 沙箱、空闲释放与带状态恢复、会话与对话分开、部署即建 agent identity、按用户隔离会话
- **ID**：foundry-agent-service-c06
- **关于**：[[foundry-agent-service]]、[[agent-runtime]]、[[entra-agent-id]]
- **关于关系**：[[foundry-agent-service]] `implements` [[agent-runtime]]；[[foundry-agent-service]] `uses` [[entra-agent-id]]
- **来源**：[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-29
- **最近核实**：2026-11-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-11-13｜旁证｜[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]｜步骤：AKS 系列自建对照，只支撑"自建这几块最费劲"
  - 官方文档｜2026-11-13｜支持｜[Hosted agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)｜Hosted Agents 文档写明的能力
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列10：为什么在AKS上自建]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 逐项对照在 AKS 上自建的九篇：Kata 节点池、默认拒绝出站、不挂 SA token、挡 IMDS 由平台负责；空闲 2~60 分钟释放计算、恢复时还原 `$HOME` 与 `/files`、30 天不活动删除、无预热池要配（对照自建时 checkpoint 每轮两次 commit 各 30~40 秒、孤儿沙箱与快照镜像要自写对账器）；"会话"（沙箱与文件）与"对话"（消息历史）分开管；部署时自动建 Entra agent identity（对照自建要用 Graph 建 blueprint、联合凭据、agent identity）；工具统一走 Toolbox、身份透传在那里处理。没覆盖的三件：跑现成编码 CLI（容器须实现 Responses / Invocations 协议）、沙箱超过 2 vCPU / 4 GiB、出站按"资源 + 动作"逐请求批准——选型见 [[foundry-agent-type-selection]]。基于文档对照，Hosted 侧未实测。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 本人实测/旁证、官方文档/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 76eff3a6
- 2026-12-25 14:23｜/edge-claims｜关于 foundry-agent-service、agent-runtime→foundry-agent-service、agent-runtime、ent…；关于关系 foundry-agent-service `implements` agen…→foundry-agent-service `implements` agen…｜不变｜边 Claim 归位：部署即建 agent identity（2026-12-25 第三轮，用户确认准则）｜校验 1039f250
