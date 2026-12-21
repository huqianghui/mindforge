---
title: "基础能量 VAD 无法区分思考停顿和说完了"
id: voice-activity-detection-c02
tags:
  - wiki
  - claim
---

### Claim: 基础能量 VAD 无法区分思考停顿和说完了
- **ID**：voice-activity-detection-c02
- **关于**：[[voice-activity-detection]]
- **来源**：[[Speech技术全景]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：语义 VAD 解决思考停顿

> 500ms 静音触发 false end-of-turn，但用户可能只是在思考。Semantic VAD 通过语义分类器解决此问题。
