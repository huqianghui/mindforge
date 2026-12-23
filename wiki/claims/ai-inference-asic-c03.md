---
title: "per-kW vs per-chip 度量口径即立场——电力成为数据中心第一约束时能效是新竞争维度"
id: ai-inference-asic-c03
tags:
  - wiki
  - claim
---

### Claim: per-kW vs per-chip 度量口径即立场——电力成为数据中心第一约束时能效是新竞争维度
- **ID**：ai-inference-asic-c03
- **关于**：[[ai-inference-asic]]
- **来源**：[[OpenAI-Jalapeño推理芯片解读]]
- **首次出现**：2026-08-26
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-26｜支持｜[[OpenAI-Jalapeño推理芯片解读]]
  - 官方文档｜2026-11-07｜支持｜[openai.com/index/openai-broadcom-jalapeno-inferenc](https://openai.com/index/openai-broadcom-jalapeno-inference-chip)｜OpenAI 官方发布
  - 第三方文章｜2026-11-07｜支持｜[finance.yahoo.com/technology/ai/articles/openai-bu](https://finance.yahoo.com/technology/ai/articles/openai-built-nvidia-beating-inference-175825708.html)
- **复核**：2026-11-07 修订——依据：依据：OpenAI 官方稿称 performance per watt 更优 https://openai.com/index/openai-broadcom-jalapeno-inference-chip；Yahoo Finance 报道额定 700W、实测持续功耗不高于 550W https://finance.yahoo.com/technology/ai/articles/openai-built-nvidia-beating-inference-175825708.html

> **修订说明（2026-11-07 修订）**：额定 700W，OpenAI 称实测持续功耗不超过 550W，因此 700W 对 1,400W 的功耗口径还略保守；per-kW 立场本身成立
>
> 以下为原记录：
> OpenAI 明确主张按单位功耗（per kW）而非按芯片（per chip）衡量推理性能。700W 的 Jalapeño 对 1,400W 的 GB300，功耗口径本身就贡献了一半的账面优势——既是合理的工程叙事（第一瓶颈从"买多少卡"变成"有多少电"），也是精心选择的营销框架。读任何厂商 benchmark 前先确认度量口径。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持、第三方文章/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1304587b
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 253f4cb5
