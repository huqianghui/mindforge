---
title: "Caveman 输出压缩零额外 API 调用，平均节省 65% output tokens"
id: caveman-token-compression-c01
tags:
  - wiki
  - claim
---

### Claim: Caveman 输出压缩零额外 API 调用，平均节省 65% output tokens
- **ID**：caveman-token-compression-c01
- **关于**：[[caveman-token-compression]]
- **来源**：[[Caveman系列01：深度解析]]
- **首次出现**：2026-04-28
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：官方仓库自述 cuts 65% of tokens；Output 压缩，另有 /caveman-compress 压缩 CLAUDE.md 等记忆文件：https://github.com/juliusbrussee/caveman ；第三方分析指出整体会话实际仅省约 4-15%（https://aifordevelopers.substack.com/p/the-complete-guide-to-caveman）与原文'独立测试仅 13-21%'同向

> Caveman 通过 SessionStart Hook 将风格约束规则注入系统提示，LLM 在同一次推理中直接生成简洁回复。官方基准：Explain React re-render bug 1180→159 tokens（-87%），Fix auth middleware 704→121（-83%），平均 1214→294 tokens（-65%）。但独立测试（Kuba Guzik）在已有简洁指令的基线下，实际节省仅 13%--21%。
