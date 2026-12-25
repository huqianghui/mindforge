---
title: "Hermes 的 Skill Validation（自动化质量检查）尚未完善（Issue #416）"
id: hermes-agent-c04
tags:
  - wiki
  - claim
---

### Claim: Hermes 的 Skill Validation（自动化质量检查）尚未完善（Issue #416）
- **ID**：hermes-agent-c04
- **关于**：[[hermes-agent]]、[[skill-pattern]]
- **关于关系**：[[hermes-agent]] `uses` [[skill-pattern]]
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-05-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/NousResearch/hermes-agent/issues/416](https://github.com/NousResearch/hermes-agent/issues/416)｜官方仓库
  - 推断｜2026-05-07｜支持｜[[Hermes-Agent与OpenClaw对比]]
- **复核**：2026-11-07 待定——依据：Issue #416 存在（https://github.com/NousResearch/hermes-agent/issues/416，标题 Skill Validation & Linting），但检索摘录未显示其当前开闭状态与是否已落地

> 当前 skill_manage 创建 Skill 时缺少自动化质量检查（Python 语法验证、YAML 格式校验等）。社区正在通过 GitHub Issue #416 推进 Skill Linting 功能。当前最佳实践是 `hermes curator run --dry-run` 预览 + 手动 pin 验证过的 Skill。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75；状态 stale→active｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ed167599
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→hermes-agent `uses` skill-pattern｜不变｜边 Claim 归位：论断说明 [[hermes-agent]] `uses` [[skill-pattern]]（2026-12-25 用户确认按预判写回）｜校验 50f4975c
