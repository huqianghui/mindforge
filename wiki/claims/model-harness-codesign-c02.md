---
title: "多模型适配成本是 per-model prompt × tool × 会话管理的笛卡尔积——\"The harness is the product\""
id: model-harness-codesign-c02
tags:
  - wiki
  - claim
---

### Claim: 多模型适配成本是 per-model prompt × tool × 会话管理的笛卡尔积——"The harness is the product"
- **ID**：model-harness-codesign-c02
- **关于**：[[model-harness-codesign]]、[[agent-harness]]
- **关于关系**：[[model-harness-codesign]] `extends` [[agent-harness]]
- **来源**：[[Agent=Model+Harness]]
- **首次出现**：2026-07-08
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：VS Code 官方博客 https://code.visualstudio.com/blogs/2026/05/15/agent-harnesses-github-copilot-vscode：Claude 用 replace_string_in_file、GPT 用 apply_patch、Gemini 需提醒用 tool-calling、Sonnet 4/4.5/Opus 各有不同 system prompt

> VS Code 第一手清单：Claude 系列用 `replace_string_in_file`、GPT 系列用 `apply_patch`；Gemini 需要专门提醒"用 tool-calling 而不是口头描述"；甚至同一家族内部（Claude Sonnet 4 / 4.5 / Opus）都拿到不同 system prompt。每接入一个新模型都要校验 tool schema、重调参数、完整重跑 agent session 评测。VS Code 团队自述 harness 才是他们花掉大部分工程时间的地方。GPT-5.5 发布后还要拉上 OpenAI 花两周、动用生产流量 A/B 才把这一个模型的 prompt 调到位——"A model release is not the end of the tuning loop"。
