---
title: "缓存 benchmark 测量纪律——只认 usage、失败不算 miss、缺失不补 0、\"机制预期 vs 真异常\"两层剥离（缓存域续证）"
id: generation-evaluation-separation-c09
tags:
  - wiki
  - claim
---

### Claim: 缓存 benchmark 测量纪律——只认 usage、失败不算 miss、缺失不补 0、"机制预期 vs 真异常"两层剥离（缓存域续证）
- **ID**：generation-evaluation-separation-c09
- **关于**：[[generation-evaluation-separation]]
- **来源**：[[Prompt-Cache系列03：Luna图文缓存实测]]
- **首次出现**：2026-09-13
- **最近更新**：2026-11-29
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-29 确认——依据：[[Prompt-Cache系列03：Luna图文缓存实测]] 自 09-16 后只有 10-14 改名；[[prefix-caching]] 2026-11-24 复核后的现行 Claim 仍以"隐式断点在图片之后的零命中是机制预期（Gotcha #1）"与"Chat API 图文异常"为准，与本条的两层剥离口径一致

> 1,899 次请求 benchmark 的可信度来自贯穿全程的测量纪律，是"验证陈述纪律"Claim 的缓存域实例：**只认 usage 不认延迟**（已命中的请求也可能耗时偏长，响应快慢不能作为命中依据）；**失败不算 miss**（HTTP 超时/500/503 单独分类，不进命中率分母）；**字段缺失记"未返回"不补 0**（Chat 未返回 cache write 字段 ≠ 写入为 0）；**图片 token 用"去图校准"差值测**（API 不单独返回 image_tokens，Δ = 带图 input − 去图校准 input ≈ 922~923）；**负对照刻意保留**（explicit 模式不标 marker 的组合按机制就不该命中，用来验证机制而非凑命中率）。异常定性的措辞纪律同样是评估侧输出规范："按官方机制修复后仍不命中"才叫异常（先剥离机制预期层——隐式断点在图片之后导致的零命中是 Gotcha #1 预期行为），且限定"本资源持续复现、疑似实现或部署差异、待厂商确认"；n=2 的 128N 旁证明确标注"纯推测，撑不起结论"。
