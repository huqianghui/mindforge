---
title: "Fusion 让用户选 effort 而不是选模型——内部按任务走 Single / Cascade / Critique，代价是同一提示两次可能走不同的模型组合，调试变难"
id: github-copilot-c02
tags:
  - wiki
  - claim
---

### Claim: Fusion 让用户选 effort 而不是选模型——内部按任务走 Single / Cascade / Critique，代价是同一提示两次可能走不同的模型组合，调试变难
- **ID**：github-copilot-c02
- **关于**：[[github-copilot]]
- **来源**：[[GitHub-Copilot系列01：产品全景与竞争格局]]
- **首次出现**：2026-11-03
- **最近更新**：2026-11-07
- **最近核实**：2026-11-03
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-03｜支持｜[[GitHub-Copilot系列01：产品全景与竞争格局]]
  - 官方文档｜2026-11-03｜支持｜[Copilot Fusion](https://github.blog/changelog/2026-10-28-route-and-orchestrate-models-with-github-copilot-fusion)

> effort 三档：Standard（日常编码，优先通用模型）、High（更难任务、更深推理）、Max（最高质量，优先最强模型）。三种工作方式：单模型直接做；便宜模型先出稿、质量检查不过再升级（Cascade）；一个模型出稿、另一个挑错、原模型修改（Critique）。管理员能看到 Fusion 从哪些模型里挑、可把某个模型单独排除出 Fusion 而不影响用户手选、可用 managed settings 设默认 effort。厂商自测 Fusion Max 在 Coding Agent Index 上距 Claude Code + Opus 5.5 Max 两分以内、token 约一半、耗时少约 40%，参考即可；"简单步骤用小模型、难点再升级"的方向本身没有争议。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.65→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5154567a
