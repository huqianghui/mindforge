---
title: "多模型阵营内部按\"可分解程度\"再分层——插件化/自改源码/SDK 分层/协议标准化四种\"可拆\"实现"
id: model-harness-codesign-c10
tags:
  - wiki
  - claim
---

### Claim: 多模型阵营内部按"可分解程度"再分层——插件化/自改源码/SDK 分层/协议标准化四种"可拆"实现
- **ID**：model-harness-codesign-c10
- **关于**：[[model-harness-codesign]]
- **来源**：[[Agent-Harness五平台对比]]
- **首次出现**：2026-08-31
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)｜官方仓库
  - 官方文档｜2026-11-24｜支持｜[earendil-works/pi](https://github.com/earendil-works/pi)｜官方仓库
  - 官方文档｜2026-11-24｜支持｜[OpenHands/software-agent-sdk](https://github.com/OpenHands/software-agent-sdk)｜官方仓库
  - 官方文档｜2026-11-24｜支持｜[aaif-goose/goose](https://github.com/aaif-goose/goose)｜官方仓库
  - 推断｜2026-08-31｜支持｜[[Agent-Harness五平台对比]]
- **复核**：2026-11-24 确认——依据：[deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)（仍是 developer preview、everything-is-a-plugin、基于 Cordis）；[earendil-works/pi](https://github.com/earendil-works/pi)（原 badlogic/pi-mono 迁来，"minimal, extensible"，不内置子 agent 与 plan mode、让 pi 自己造或装包）；[OpenHands/software-agent-sdk](https://github.com/OpenHands/software-agent-sdk)（SDK 与远程 agent server 分层）；[aaif-goose/goose](https://github.com/aaif-goose/goose)（已迁入 Linux 基金会下的 Agentic AI Foundation，拆出可复用组件库 oi-kit，扩展仍走 MCP、对外走 ACP）。四种"可拆"方式不变，只有归属变了，置信度不动

> 五平台横评给绑定光谱补了第二维：绑定 × 可分解的十字定位。Codex 绑定深 + 不可拆（体验最完整、控制权最少，loop 与 session 存储不可替换）；多模型阵营内部按可分解方式分四型——**dsh** 插件化（Cordis 内核 + capability seams，loop 也是插件，sub-agent seam 五 provider 含 Codex/Claude Code）；**pi** 极简内核可自改（primitives not features，空 system prompt + 四工具，self-modifying 一等公民）；**OpenHands** SDK 分层（agent 逻辑/远程沙箱/接口层解耦，拆的粒度是架构层而非能力件）；**Goose** 协议标准化（extension 即 MCP server，把拆解外包给 MCP/ACP 标准）。选型核心判据不是功能清单，而是"你要对 harness 拥有多大控制权、控制发生在哪一层"。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f495300f
