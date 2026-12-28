---
title: "OMC 把专职 agent 分车道编入目录，Domain Specialists 一组把测试策略、质量、设计、文档、依赖评估等领域判断写进角色提示"
id: oh-my-claude-code-c02
tags:
  - wiki
  - claim
---

### Claim: OMC 把专职 agent 分车道编入目录，Domain Specialists 一组把测试策略、质量、设计、文档、依赖评估等领域判断写进角色提示
- **ID**：oh-my-claude-code-c02
- **关于**：[[oh-my-claude-code]]
- **来源**：[[Vibe-Coding系列10：oh-my-claude-code|Vibe Coding系列10]]
- **首次出现**：2026-04-13
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列10：oh-my-claude-code|Vibe Coding系列10]]
  - 官方文档｜2026-12-28｜限定｜[oh-my-claudecode AGENTS.md](https://github.com/Yeachan-Heo/oh-my-claudecode/blob/main/AGENTS.md)｜agent 目录分 Build/Analysis Lane、Review Lane、Domain Specialists、Product Lane、Coordination；Domain Specialists 为 dependency-expert、test-engineer、quality-strategist、designer、writer、qa-tester、git-master、researcher；仓库 CLAUDE.md 以 plan → execute → review → verify 为 Tier-0 主流程
- **复核**：2026-12-28 修订——依据：[oh-my-claudecode AGENTS.md](https://github.com/Yeachan-Heo/oh-my-claudecode/blob/main/AGENTS.md)

> **原论断**：Domain 车道是 OMC 最独特的设计
>
> **修订说明（2026-12-28 修订）**：车道分组仍在，但它是 agent 目录的组织方式，不是 OMC 的主流程（现为 plan → execute → review → verify，另有 team、autopilot、ralph 等可直接调用的流程）。原来"最独特""其他框架都没有系统化的领域判断注入"两句没有依据，去掉；原来正文里"AI 缺的是专业判断标准"这层用意由专职角色提示承担。
>
> 以下为原记录：
>
> 解决"AI 缺的不是编码能力而是专业判断标准"的问题，其他框架都没有系统化的领域判断注入机制。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 14444eec
- 2026-12-28 11:25｜/revalidate｜论断 Domain 车道是 OMC 最独特的设计→OMC 把专职 agent 分车道编入目录，Domain Specialist…；最近更新 2026-04-13→2026-12-28；复核 2026-11-07 待定——依据：本轮未在 OMC 官方资料里查到「Doma…→2026-12-28 修订——依据：[oh-my-claudecode AGE…；新增证据 官方文档/限定；引文改写｜状态 stale→active｜修订：仓库目录里 Domain Specialists 仍是一组专职角色，但"最独特""其他框架都没有"无依据，车道也已不是主流程（主流程是 plan → execute → review → verify）｜校验 8733a5d2
