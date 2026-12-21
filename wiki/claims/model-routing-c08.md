---
title: "产品侧把路由做成\"选 effort 不选模型\"——Copilot Fusion 按任务在 Single / Cascade / Critique 三种工作方式里选，代价是同一提示两次可能走不同模型组合"
id: model-routing-c08
tags:
  - wiki
  - claim
---

### Claim: 产品侧把路由做成"选 effort 不选模型"——Copilot Fusion 按任务在 Single / Cascade / Critique 三种工作方式里选，代价是同一提示两次可能走不同模型组合
- **ID**：model-routing-c08
- **关于**：[[model-routing]]
- **来源**：[[GitHub-Copilot系列01：产品全景与竞争格局]]
- **首次出现**：2026-11-03
- **最近更新**：2026-11-04
- **置信度**：0.6
- **状态**：active

> 用户选 Standard / High / Max 三档 effort；Fusion 内部按任务选：单模型直接做（Single）、便宜模型先出稿质量检查不过再升级强模型（Cascade）、一个模型出稿另一个挑错原模型修改（Critique）。管理员可见候选模型池、可单独把某模型排除出 Fusion 而不影响用户手选、可用 managed settings 设默认档。厂商自测：Fusion Max 在 Coding Agent Index 上距 Claude Code + Opus 5.5 Max 两分以内、token 约一半、耗时少约 40%（无独立复现）。与"任务级绑定"一条呼应：路由对用户隐藏后，调试与复现成本上升。
