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
- **来源**：[[Hermes-Agent与OpenClaw对比]]
- **首次出现**：2026-05-07
- **最近更新**：2026-05-07
- **置信度**：0.7
- **状态**：stale
- **证据类型**：产品与服务
- **复核**：2026-11-07 待定——依据：Issue #416 存在（https://github.com/NousResearch/hermes-agent/issues/416，标题 Skill Validation & Linting），但检索摘录未显示其当前开闭状态与是否已落地

> 当前 skill_manage 创建 Skill 时缺少自动化质量检查（Python 语法验证、YAML 格式校验等）。社区正在通过 GitHub Issue #416 推进 Skill Linting 功能。当前最佳实践是 `hermes curator run --dry-run` 预览 + 手动 pin 验证过的 Skill。
