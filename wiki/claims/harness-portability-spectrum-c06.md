---
title: "harness 与 runtime 是否绑死只看一条——harness 是不是平台自己的代码；不是的话一个 runtime 可托管多种 harness、一种 harness 可跑在多个 runtime"
id: harness-portability-spectrum-c06
tags:
  - wiki
  - claim
---

### Claim: harness 与 runtime 是否绑死只看一条——harness 是不是平台自己的代码；不是的话一个 runtime 可托管多种 harness、一种 harness 可跑在多个 runtime
- **ID**：harness-portability-spectrum-c06
- **关于**：[[harness-portability-spectrum]]、[[agent-harness]]
- **关于关系**：[[harness-portability-spectrum]] `extends` [[agent-harness]]
- **来源**：[[Agent基础设施系列04：Framework层与三层串联]]
- **首次出现**：2026-11-02
- **最近更新**：2026-12-21
- **最近核实**：2026-12-21
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列04：Framework层与三层串联]]
- **复核**：2026-12-21 修订（冲突 #10）——依据：[[copilot-studio-harness-selection-c01]]（官方现列三种 harness）；旧的三分运行时映射标为 2026-10 口径

> Copilot Studio 里选 harness 就是选 runtime（2026-10 口径：Standard 跑经典运行时、GitHub Copilot 跑 Agentic Runtime、Copilot Chat 由 M365 Copilot 编排器执行；2026-11-24 起官方现列三种 harness——Microsoft Copilot、Customer Conversation、Standard，Copilot Chat 已移出现行选项），因为在这类平台里"运行时"本身就是 harness 的实现，所以创建后不能互转、调用入口与计费也跟着不同。自建或自带 harness 的栈里两者解耦：kagent 的 Harness 字段可选 ADK、Claude Code、Codex 或自定义镜像（一 runtime 多 harness）；MAF 写的 agent 打成镜像既能上 Hosted Agent 也能上 kagent（一 harness 多 runtime）。Foundry 两种情况并存：Prompt Agent 绑死，Hosted Agent 只提供执行环境。本页其他 Claim 讲 harness 内资产（skill / MCP / hook）能否跨宿主，这条讲 harness 本身能否换宿主，两者叠加才是完整的锁定评估（锁定矩阵见 [[agent-infra-three-layers]]）。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 58874f9c
