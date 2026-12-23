---
title: "基础能量 VAD 无法区分思考停顿和说完了"
id: voice-activity-detection-c02
tags:
  - wiki
  - claim
---

### Claim: 基础能量 VAD 无法区分思考停顿和说完了
- **ID**：voice-activity-detection-c02
- **关于**：[[voice-activity-detection]]、[[speech-technology-stack]]
- **来源**：[[Speech技术全景]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-13｜支持｜[[Speech技术全景]]
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：语义 VAD 解决思考停顿

> 500ms 静音触发 false end-of-turn，但用户可能只是在思考。Semantic VAD 通过语义分类器解决此问题。

> 2026-12-23 合并重复 Claim：speech-technology-stack-c02 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6825fa05
- 2026-12-23 11:42｜Claude Code（合并重复）｜关于 [[voice-activity-detection]]→[[voice-activity-detection]]、[[speech-t…；引文改写｜不变｜同一论断重复建了多条，按 extractor 规则并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 38c2b35f
