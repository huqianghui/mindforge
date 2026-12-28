---
title: "Hermes 与 OpenClaw 都是每台主机一个常驻 gateway 进程；Hermes 用一个 AIAgent 类服务所有入口、每条消息带上会话历史新建实例，OpenClaw 的 Node 是接入的设备、提供设备能力"
id: hermes-agent-c05
tags:
  - wiki
  - claim
---

### Claim: Hermes 与 OpenClaw 都是每台主机一个常驻 gateway 进程；Hermes 用一个 AIAgent 类服务所有入口、每条消息带上会话历史新建实例，OpenClaw 的 Node 是接入的设备、提供设备能力
- **ID**：hermes-agent-c05
- **关于**：[[hermes-agent]]、[[openclaw-agent-gateway]]
- **关于关系**：[[hermes-agent]] `contrasts` [[openclaw-agent-gateway]]
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-05-07｜支持｜[[Hermes-Agent与OpenClaw对比]]｜失效：文章把 OpenClaw 的 Node 当作可横向扩展的执行面，与官方架构文档不符（2026-12-28 复核）
  - 官方文档｜2026-12-28｜反对｜[OpenClaw Gateway architecture](https://docs.openclaw.ai/concepts/architecture)｜失效：反对的是修订前的旧标题（"Gateway+Node 分布式"），标题已改为新结论，改记为下一条支持；原说明：原句：A single long-lived Gateway owns all messaging surfaces；One Gateway per host；Nodes (macOS/iOS/Android/headless) declare role: node with explicit caps/commands——Node 是设备，不是 agent 执行节点
  - 官方文档｜2026-12-28｜支持｜[Hermes Agent Architecture](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/developer-guide/architecture.md)｜One AIAgent class serves CLI, gateway, ACP, batch, and API server；Gateway 是 Long-running process with 25+ platform adapters；每条消息 create AIAgent with session history；SQLite + FTS5 会话存储
  - 官方文档｜2026-12-28｜支持｜[OpenClaw Gateway architecture](https://docs.openclaw.ai/concepts/architecture)｜原句：A single long-lived Gateway owns all messaging surfaces；One Gateway per host；Nodes (macOS/iOS/Android/headless) declare role: node with explicit caps/commands——支持新标题里"每台主机一个常驻 gateway、Node 是接入的设备"
- **复核**：2026-12-28 修订——依据：[OpenClaw Gateway architecture](https://docs.openclaw.ai/concepts/architecture)、[Hermes Agent Architecture](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/developer-guide/architecture.md)

> **原论断**：Hermes 采用单体持久进程架构，与 OpenClaw 的 Gateway+Node 分布式架构形成对比
>
> **修订说明（2026-12-28 修订）**：原论断把 OpenClaw 说成"Gateway 控制面 + Agent Node 执行面、可多实例横向扩展"，与官方架构文档不符：每台主机只有一个常驻 Gateway，Node 是 macOS / iOS / Android / headless 设备，声明自己的能力与命令。Hermes 一侧的 gateway 同样是常驻进程，所以"单体 vs 分布式"的对比不成立；两者的差别在 agent 怎么组织——Hermes 一个 AIAgent 类服务 CLI、gateway、ACP、API server，每条消息带上会话历史新建实例；平台适配器现为 25+（原写 15+）。会话存储 SQLite + FTS5 属实。
>
> 以下为原记录：
>
> Hermes 是单 AIAgent 对象包含所有模块（Prompt Builder + LLM Provider + Tool Scheduler + Memory + Skill System + Curator），通过 Gateway 对接 15+ 平台。内存存储使用 SQLite + FTS5 全文索引。OpenClaw 则解耦为 Gateway（控制面）+ Agent Node（执行面），支持多实例横向扩展。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 34115779
- 2026-12-28 11:29｜/revalidate｜论断 Hermes 采用单体持久进程架构，与 OpenClaw 的 Gateway+…→Hermes 与 OpenClaw 都是每台主机一个常驻 gateway 进程…；最近更新 2026-05-07→2026-12-28；复核 2026-11-07 待定——依据：Hermes 单体架构/15+ 平台/SQ…→2026-12-28 修订——依据：[OpenClaw Gateway arc…；新增证据 官方文档/反对、官方文档/支持；引文改写｜状态 stale→conflicting｜修订：两边都是每台主机一个常驻 gateway 进程，"单体 vs 分布式"不成立；OpenClaw 的 Node 是接入设备不是执行面；平台数 15+ 改 25+｜校验 a909c8ae
- 2026-12-28 11:30｜/revalidate｜新增证据 官方文档/支持；证据说明改动 推断 2026-05-07（标失效）；证据说明改动 官方文档 2026-12-28（标失效）｜等级 待验证→可用；置信度 0.5→0.75；状态 conflicting→active｜修订：OpenClaw 文档反对的是旧标题，标失效后改记为对新标题的支持；旧推断证据标失效｜校验 32334fad
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 hermes-agent `contrasts` openclaw-agent…→hermes-agent `contrasts` openclaw-agent…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 943096c2
