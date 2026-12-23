---
title: "单机缓存+智能路由是规模化服务的工程选择——命中本质是概率事件，15 RPM 是溢出经验阈值非硬限"
id: prefix-caching-c09
tags:
  - wiki
  - claim
---

### Claim: 单机缓存+智能路由是规模化服务的工程选择——命中本质是概率事件，15 RPM 是溢出经验阈值非硬限
- **ID**：prefix-caching-c09
- **关于**：[[prefix-caching]]
- **来源**：[[Prompt-Cache系列01：两代缓存框架对比]]
- **首次出现**：2026-09-13
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[Prompt caching | OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching)｜单机缓存与 15 RPM 原文
  - 推断｜2026-09-13｜支持｜[[Prompt-Cache系列01：两代缓存框架对比]]｜为什么不用 Redis 四点
  - 本人实测｜2026-09-13｜旁证｜[[Prompt-Cache系列01：两代缓存框架对比]]｜同图偶发 miss、新副本首次 miss，只支撑"命中是概率事件"一点
- **复核**：2026-11-24 确认——依据：[Prompt caching | OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching)（"Cached states live on individual machines, where traffic above 15 requests per minute can lead to overflow routing"；KV 张量可存于 GPU-local storage；5.6+ 由 OpenAI 自动路由，`prompt_cache_key` 只用于分开计量；keys 不把请求钉到某台机器、也不保证命中）。与原记录同一官方来源，置信度不升

> 官方原文：缓存状态（encrypted KV tensors）存放在 **GPU-local storage 的单台机器**上，请求只有被路由到"恰好持有未过期匹配条目"的机器才能命中；单一前缀流量超过 15 requests/min 可能触发 overflow routing——不是配额、不报错不拒绝，代价是命中率下降，且官方未给出随 GPU/显存/模型/context 变化的参数化公式，不要自行外推。为什么不用 Redis 类分布式缓存（**推断，非官方结论**）：① 缓存对象是 KV 张量，几千 token 前缀可达 GB 级，非 Redis 典型 KB~MB 对象；② prefill 需以显存带宽量级供给 GPU，跨网搬运 GB 张量的时间会吃掉计算节省——工程选择是"把请求路由到数据所在机器"而非搬数据；③ 不是做不到是权衡——业界存在分布式方案（NVIDIA Dynamo KV-aware routing + 显存→内存→SSD→对象存储多级 offload）；④ 隐私不是主因（加密/组织隔离/区域边界是策略层手段）。推论：任何"配置对了就保证命中"的说法都不成立——实测同图偶发 miss、新副本首次 miss 后续命中（`routing.serving_pipereplica` 字段旁证预热模型）。GPT-5.6+ 后 `prompt_cache_key` 语义从优化路由变为**计量隔离**（key 变化可能让 usage 报 miss 而物理上没 miss），旧时代"按流量拆 key"的最佳实践不能原样搬。

## 修改记录

- 2026-12-23 10:52｜迁移（试跑）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、本人实测/旁证｜等级 （无）→可用；置信度 0.8（缓存位置为官方原文；Redis 之问四点为已标注的工程推断）→0.75｜按 wiki/_scoring.md 整理证据项，等级由脚本计算｜校验 af42a318
