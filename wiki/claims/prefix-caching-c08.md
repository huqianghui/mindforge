---
title: "写入计费经济学——三类费率互斥非附加费、写入是增量 delta、explicit-only 免掉永不复用尾部的写入费"
id: prefix-caching-c08
tags:
  - wiki
  - claim
---

### Claim: 写入计费经济学——三类费率互斥非附加费、写入是增量 delta、explicit-only 免掉永不复用尾部的写入费
- **ID**：prefix-caching-c08
- **关于**：[[prefix-caching]]
- **来源**：[[Prompt-Cache系列02：显式断点与Cache-Write计费]]
- **首次出现**：2026-09-13
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[Prompt caching | OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching)｜计费公式与"not an additive fee"原文
  - 本人实测｜2026-09-13｜支持｜[[Prompt-Cache系列02：显式断点与Cache-Write计费]]｜Azure usage 字段，n=3（首次写 5,676；换图后读 5,676 写 0；纯文字第二轮写 63~71）
- **复核**：2026-11-24 修订——依据：[Prompt caching | OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching)（"Cache-write pricing is not an additive fee"；官方给出扩到门槛的通用成本式 N×L 对比 M[w+(N−1)r]；新增 12 小时寿命 2.5× 写入与 0.05× 读取档位；30 分钟读取把有效期刷新到读取后至少 30 分钟，不重启 12 小时时钟）

> 每个输入 token 按且仅按三类之一计费：普通 1× / 写入 w / 读取 r，官方明确 "not an additive fee"（默认 30 分钟寿命 w=1.25；Responses API 的 12 小时寿命 w=2.5；r 多数模型 0.1，GPT-6.2 Astra / Sol 与 GPT-6.1 Sol / Terra 为 0.05）。写入是**增量（delta）**不是整套重写——同一请求可同时 `cached_tokens>0` 且 `cache_write_tokens>0`（实测：固定长文首次写 5,676，换新图后读 5,676 写 0；纯文字第二轮读 4,797 只为新增段写 63~71）。经济性（前缀用 N 次的总成本 = w + (N−1)r，对比不缓存的 N）：w=1.25、r=0.1 时只用一次净亏（1.25× vs 1×）、两次回本（1.35× vs 2×）、十次 2.15×（vs 10×）；r=0.05 时两次 1.30×、十次 1.70×；12 小时寿命 w=2.5 时两次仍亏（2.6× vs 2×）、三次才回本（2.7× vs 3×），只适合确定会长时间高频复用的稳定前缀。30 分钟读取会把有效期刷新到读取后至少 30 分钟。前缀不足 1,024 可见 token 门槛时"扩到门槛"的 break-even 原始长度按官方通用式 L = M[w+(N−1)r]/N 计算：w=1.25、r=0.1 时为 102.4 + 1177.6/N，r=0.05 时为 51.2 + 1228.8/N。**explicit-only 模式让最后一个显式断点之后的动态尾部（如每次一张新图）不产生写入**——"固定前缀+永不复用尾部"负载下隐式兜底是反向优化（每次为尾部付 1.25× 纯浪费），实测 explicit 配置第二轮写入为 0。另一个易反的方向性：槽位是上限不是配额——explicit-only 把隐式断点整体关掉，不标断点=该请求不用缓存，绝不会自动补隐式断点。因果三层也要分清：读取以此前实际保存过状态为前提（旧模型 in_memory 同样有写入动作、只是不收费）；当前命中≠当前写入；写过也不保证命中。字段缺失≠0：Chat API 未返回 cache write 字段时不能认定写入量或费用为 0，计费口径待厂商澄清。

## 修改记录

- 2026-12-23 10:52｜迁移（试跑）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、本人实测/支持｜等级 （无）→已验证；置信度 0.8（官方计费公式 + Azure 实测 usage 双证据）→0.9｜按 wiki/_scoring.md 整理证据项，等级由脚本计算｜校验 f5a90b6e
