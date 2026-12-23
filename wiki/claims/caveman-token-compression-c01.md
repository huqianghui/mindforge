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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/juliusbrussee/caveman](https://github.com/juliusbrussee/caveman)｜官方仓库
  - 第三方文章｜2026-11-07｜支持｜[aifordevelopers.substack.com/p/the-complete-guide-](https://aifordevelopers.substack.com/p/the-complete-guide-to-caveman)
  - 推断｜2026-04-28｜支持｜[[Caveman系列01：深度解析]]
- **复核**：2026-11-07 确认——依据：官方仓库自述 cuts 65% of tokens；Output 压缩，另有 /caveman-compress 压缩 CLAUDE.md 等记忆文件：https://github.com/juliusbrussee/caveman ；第三方分析指出整体会话实际仅省约 4-15%（https://aifordevelopers.substack.com/p/the-complete-guide-to-caveman）与原文'独立测试仅 13-21%'同向

> Caveman 通过 SessionStart Hook 将风格约束规则注入系统提示，LLM 在同一次推理中直接生成简洁回复。官方基准：Explain React re-render bug 1180→159 tokens（-87%），Fix auth middleware 704→121（-83%），平均 1214→294 tokens（-65%）。但独立测试（Kuba Guzik）在已有简洁指令的基线下，实际节省仅 13%--21%。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、第三方文章/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d17c4908
