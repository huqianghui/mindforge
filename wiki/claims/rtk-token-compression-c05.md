---
title: "RTK 四大过滤策略实现确定性压缩"
id: rtk-token-compression-c05
tags:
  - wiki
  - claim
---

### Claim: RTK 四大过滤策略实现确定性压缩
- **ID**：rtk-token-compression-c05
- **关于**：[[rtk-token-compression]]
- **来源**：[[Caveman系列02：与RTK对比]]
- **首次出现**：2026-04-30
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：RTK 官方仓库 https://github.com/rtk-ai/rtk 列出 Smart Filtering / Grouping / Truncation / Deduplication 四策略，<10ms 开销

> 智能过滤（去噪音/注释/空白）、分组（按目录/类型聚合）、截断（仅保留失败用例）、去重（合并重复日志行并计数）。与 Caveman 的概率性输出压缩不同，RTK 基于确定性算法，效果稳定可预测，每命令处理开销 <10ms。
