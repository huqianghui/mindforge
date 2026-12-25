---
title: "微软的三种托管 agent platform 打包的层数不同——Copilot Studio 三层全包、Foundry 的 Prompt Agent 全包而 Hosted Agent 只托管 runtime、Copilot Managed Runtime 托管的是应用而不是 agent；Agent 365 只做狭义 platform"
id: agent-platform-c01
tags:
  - wiki
  - claim
---

### Claim: 微软的三种托管 agent platform 打包的层数不同——Copilot Studio 三层全包、Foundry 的 Prompt Agent 全包而 Hosted Agent 只托管 runtime、Copilot Managed Runtime 托管的是应用而不是 agent；Agent 365 只做狭义 platform
- **ID**：agent-platform-c01
- **关于**：[[agent-platform]]、[[copilot-studio]]、[[foundry-agent-service]]、[[copilot-managed-runtime]]、[[foundry-agent-type-selection]]
- **关于关系**：[[copilot-studio]] `implements` [[agent-platform]]；[[foundry-agent-service]] `implements` [[agent-platform]]；[[copilot-managed-runtime]] `implements` [[agent-platform]]；[[foundry-agent-type-selection]] `belongs-to` [[agent-platform]]
- **来源**：[[Agent基础设施系列04：Framework层与三层串联]]、[[Foundry-Agent三种形态对比与选型]]、[[Copilot-Studio系列03：四种Harness对比与选型]]、[[Agent基础设施系列01：三层划分与自建路线]]
- **首次出现**：2026-11-16
- **最近更新**：2026-12-21
- **最近核实**：2026-12-21
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[Agent基础设施系列04：Framework层与三层串联]]
  - 推断｜2026-11-16｜支持｜[[Foundry-Agent三种形态对比与选型]]
  - 推断｜2026-11-16｜支持｜[[Copilot-Studio系列03：四种Harness对比与选型]]
  - 推断｜2026-11-16｜支持｜[[Agent基础设施系列01：三层划分与自建路线]]
- **复核**：2026-12-21 修订（冲突 #10）——依据：[[copilot-studio-harness-selection-c01]]；运行时映射标为 2026-10 口径并补官方现列三种 harness

> Copilot Studio：agent 定义是 Dataverse 的一行，选 harness 就是选 runtime（2026-10 口径的经典运行时 / Agentic Runtime / M365 Copilot 编排器；官方现列 Microsoft Copilot、Customer Conversation、Standard 三种 harness），治理横跨 Power Platform 与 M365 两个 admin center，三层都定死、建后不能互转（[[copilot-studio]]）。Foundry Agent Service：Prompt Agent 的 planner 与 state 全是平台黑盒；Hosted Agent 是"framework 自选、runtime 托管"——每会话 VM 沙箱、空闲回收与带状态恢复、Entra agent identity、Responses / Invocations 端点，Hosted Agent 本身就是托管的 agent runtime（[[foundry-agent-service]]）。Copilot Managed Runtime：M365 侧托管的是企业内部 SPA 应用，替你承担 Entra 登录、分享、条件访问与 DLP，代价是没有自有后端与网络控制，后端只能经 Connector，连 Copilot Studio agent 都调不到（[[copilot-managed-runtime]]）。Agent 365：只有注册表、身份与合规，不运行任何 agent，自家、第三方、自建的 agent 都能登记进来。选型就是看被定死的格子里有没有将来一定要改的东西（锁定矩阵见 [[agent-infra-three-layers]]）。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b1144cb5
- 2026-12-25 14:23｜/edge-claims｜关于 agent-platform、copilot-studio、foundry-a…→agent-platform、copilot-studio、foundry-a…；关于关系 copilot-studio `implements` agent-platf…→copilot-studio `implements` agent-platf…｜不变｜边 Claim 归位：三种托管平台打包的层数不同（2026-12-25 第三轮，用户确认准则）｜校验 f38e808e
