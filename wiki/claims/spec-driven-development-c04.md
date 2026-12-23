---
title: "V-Model 双轨——每层规格配对测试规格，用确定性脚本验证追溯"
id: spec-driven-development-c04
tags:
  - wiki
  - claim
---

### Claim: V-Model 双轨——每层规格配对测试规格，用确定性脚本验证追溯
- **ID**：spec-driven-development-c04
- **关于**：[[spec-driven-development]]
- **来源**：[[Spec-Kit系列00：SDD、TDD与V-Model融合]]
- **首次出现**：2026-07-20
- **最近更新**：2026-07-21
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-20｜支持｜[[Spec-Kit系列00：SDD、TDD与V-Model融合]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep wiki/Notes/paper 关键词，未见相反表述）；关键词 Power Inversion、V-Model、Test-First

> spec-kit-v-model 扩展把 SDD 与 V-Model 融合：左轨规格分解（需求→架构→详设）每层配对右轨测试规格，Traceability Matrix 由确定性脚本（非 LLM）验证覆盖率。其 Compliant 模式含 8 阶段验证门，Hybrid 模式绕过验证门则不构成合规证据。金融行业（SR 11-7 / ECB TRIM / BCBS 239 / PCI DSS / SOX）的准 V-Model 要求是此扩展的现实需求来源。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 7a716e84
