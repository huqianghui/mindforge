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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/rtk-ai/rtk](https://github.com/rtk-ai/rtk)｜官方仓库
  - 推断｜2026-04-30｜支持｜[[Caveman系列02：与RTK对比]]
- **复核**：2026-11-07 确认——依据：RTK 官方仓库 https://github.com/rtk-ai/rtk 列出 Smart Filtering / Grouping / Truncation / Deduplication 四策略，<10ms 开销

> 智能过滤（去噪音/注释/空白）、分组（按目录/类型聚合）、截断（仅保留失败用例）、去重（合并重复日志行并计数）。与 Caveman 的概率性输出压缩不同，RTK 基于确定性算法，效果稳定可预测，每命令处理开销 <10ms。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cc532476
