---
title: "三层优化覆盖 token 消耗全链路——官方宣称联合节省约 78%，独立实测显著更低"
id: three-layer-token-optimization-c01
tags:
  - wiki
  - claim
---

### Claim: 三层优化覆盖 token 消耗全链路——官方宣称联合节省约 78%，独立实测显著更低
- **ID**：three-layer-token-optimization-c01
- **关于**：[[three-layer-token-optimization]]
- **来源**：[[Caveman系列02：与RTK对比]]
- **首次出现**：2026-04-30
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-30｜支持｜[[Caveman系列02：与RTK对比]]
  - 第三方文章｜2026-11-07｜支持｜[blog.jetbrains.com/ai/2026/07/rtk-claude-code-toke](https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings)
- **复核**：2026-11-07 降级——依据：依据：JetBrains 对 token 节省工具的配对基准 https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings ——caveman 宣称 -65%，实测 -8.5%；rtk 宣称 -60 到 -90%，实测 +7.6%（80 个配对任务）

> **现行结论（2026-11-07 降级）**：“联合节省 ~78%”是单个 30 分钟会话的估算，缺少 A/B 实测，且被独立基准明显反驳。
>
> 以下为原记录：
> 30 分钟会话估算：LLM 输出 12,000→4,200（Caveman -65%）、命令输出 118,000→23,900（RTK -80%）、记忆文件 900→486（compress -46%），总计 130,900→28,586（-78%）。RTK 绝对节省量最大（命令输出占总量 ~90%），Caveman 在纯对话场景不可替代。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、第三方文章/支持｜等级 （无）→待验证；置信度 0.4→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9f18b292
