---
title: "前缀缓存（Prefix Caching）"
created: "2026-06-29"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - inference
  - prefix-caching
  - kv-cache
  - vllm
  - sglang
aliases:
  - "Prompt Cache"
  - "prompt caching"
  - "前缀缓存"
  - "Prefix Caching"
  - "Prefix Cache"
related:
  - "[[llm-serving]]"
  - "[[distributed-training-parallelism]]"
  - "[[model-routing]]"
---

# 前缀缓存（Prefix Caching）

## 摘要

前缀缓存是 LLM 推理的核心省算优化：多条请求开头若干 token 完全相同时，这段公共前缀的 KV 只算一次、供所有请求共享，省掉重复 prefill。它隐含两条假设——缓存单位是 token 粒度的 (K,V)、且 KV prefill 后只读可任意共享——纯 Transformer 完美满足。但 2025–2026 年的架构迁移把它推到了失效边缘：Hybrid 线性注意力架构（见 [[hybrid-linear-attention-architecture]]）的线性层维护的是固定大小的循环状态，三条假设全破（原地更新无法定位前缀、状态体积大一个量级、kernel 只能 chunk 边界 checkpoint）。结果是 Qwen3.5 这类 Hybrid 模型即使显式开 `--enable-prefix-caching`，命中率也长期为 0。Hybrid 还要同时管两套异构缓存，多模态"图像在前"再截断公共前缀，speculative decoding 与之争用同一套状态存档能力——多个杀手叠加，命中趋近于零。

在服务化封装层（OpenAI/Azure OpenAI 的 prompt caching），同一机制于 GPT-5.6 起从透明后台优化变为**可控制、可计量、单独计费的一等机制**：断点可显式指定、写入单独计费（默认 30 分钟寿命 1.25×，可选 12 小时寿命 2.5×）、命中按精确边界报告、缓存驻留单机靠智能路由命中——命中本质是概率事件，缓存经济学进入"在哪断、写多少、复用几次"的精算维度。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[prefix-caching-c01]] prefix caching 成立的两条隐含假设（待验证 · active）
- [[prefix-caching-c02]] 线性注意力的循环状态破坏 prefix caching 的三条假设（可用 · active）
- [[prefix-caching-c03]] Hybrid 难点在同时管两套异构缓存，对齐策略牺牲短请求命中（待验证 · active）
- [[prefix-caching-c04]] 多模态请求把图像放在最前，会让前缀缓存命中率大幅下降（待验证 · active）
- [[prefix-caching-c05]] speculative decoding 与 prefix caching 在 Hybrid 上争用同一套状态存档能力（可用 · active）
- [[prefix-caching-c06]] 缓存经济学首次有跨厂商价格实证——缓存命中价是独立竞争维度，prompt 结构越稳定越占优（可用 · active）
- [[prefix-caching-c07]] GPT-5.6 把 prompt caching 变为一等机制——控制权/计费/报告三换轨，128N 是报告取整口径而非放置规则（已验证 · active）
- [[prefix-caching-c08]] 写入计费经济学——三类费率互斥非附加费、写入是增量 delta、explicit-only 免掉永不复用尾部的写入费（已验证 · active）
- [[prefix-caching-c09]] 单机缓存+智能路由是规模化服务的工程选择——命中本质是概率事件，15 RPM 是溢出经验阈值非硬限（可用 · active）
- [[prefix-caching-c10]] 隐式断点的结构敏感性与 API 层分叉——"共享前缀≠缓存前缀"的多模态实测复刻，API 是缓存能力差异的独立变量（已验证 · active）
- [[prefix-caching-c11]] 推理基建判据跨域成立——VLA 的 prefill/decode 类比与视频 token 自回归的 KV cache 继承（待验证 · active）
- [[prefix-caching-c12]] 缓存不跨模型共享是模型路由的硬约束——切换模型要算历史读取的总账，任务级绑定与最小保持时间由此而来（待验证 · active）
- [[prefix-caching-c13]] agent 负载下前缀缓存要靠编排层守住——Dynamo 这类分布式编排按会话把请求送到持有 KV 的 worker、按优先级排队、把关键前缀钉住不被 LRU 驱逐；agent 侧要随请求带上延迟敏感度、预估输出长度与缓存控制提示（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[hybrid-linear-attention-architecture-c04]] Qwen3.5 短前缀缓存命中近零是架构迁移的副作用，不是 bug（待验证 · active）
- [[model-routing-c07]] 模型和推理强度要放进同一个联合选择——换 effort 能保留前缀缓存、比换模型便宜；分两次问会拼出不合法的组合；用户意图靠显式策略头传递，不能从 effort 值猜；价格未知时禁止按成本降档（待验证 · active）

**说明本页关联的 Claim**

- [[hybrid-linear-attention-architecture]] `constrains` 本页：[[hybrid-linear-attention-architecture-c04]]
- [[inference-routing]] `uses` 本页：[[prefix-caching-c13]]
- 本页 `constrains` [[model-routing]]：[[model-routing-c07]]、[[prefix-caching-c12]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 3 条：修订 3（c04 c12 c13）
- 2026-12-13：Dynamo 那条补适用范围——AGC 推理网关上前缀缓存亲和尚无验证数据（[[inference-routing]]）。
- 2026-09-16：注入 Prompt Cache 系列01~03 四条 Claims（两代框架三换轨/写入计费经济学/单机缓存+智能路由/结构敏感性与 API 层分叉）——页面从推理引擎层扩展到服务化封装层，C 类 83% stale 获最强 active 回填；摘要补服务层一段。
- 2026-09-04：注入六层降本文 Claim——缓存经济学获得首个跨厂商价格实证维度（此前 Claims 聚焦命中率机制，本条补商业面）。页面脱离 stale（08-21 曾跨线）。
- 2026-06-22：从 Qwen3.5 缓存命中归零的真实客户问题出发，理清 prefix caching 的两条隐含假设、线性注意力循环状态如何三条全破、Hybrid 双缓存难题、多模态与 speculative decoding 两个叠加杀手。
- 2026-09-28：注入 Codex Desktop 系列07 Claim——缓存经济学从"单模型内命中率与计费"延伸到"跨模型切换总账"，成为模型路由粒度（任务级绑定）的直接依据。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3、确认 2
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 4 条
- 2026-11-24：/revalidate——修订 2（三换轨补 30 分钟 / 12 小时两档写入与 0.05× 读取档位；写入经济学改写为官方通用式并给出各档位回本点）、确认 2（单机缓存与 15 RPM 溢出、Chat API 图文异常；诊断工具官方写明仅 Responses）。

## 关联概念

- [[llm-serving]] — `part-of` 贯穿推理服务各层的缓存主线
- [[model-routing]] — `constrains` 缓存不跨模型共享，切换模型要算历史读取的总账

## 来源日记

- [[Scaling-Agentic-AI-with-NVIDIA-Dynamo-on-Azure]] — 分布式推理编排与单机引擎分层、agent hints、KV 感知路由与 pinning
- [[2026-06-22-周一]] — speculative decoding 与 prefix caching 在 Hybrid 上的冲突、客户落地分步处理
- [[线性注意力时代的推理架构系列02：Prefix-Caching]] — 两条假设、三个障碍、双缓存难题、多模态杀手
- [[线性注意力时代的推理架构系列03：vLLM与SGLang]] — vLLM Hybrid KV Cache Manager 与 SGLang MambaRadixCache 框架支持对比
- [[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]] — 跨厂商缓存命中价对比、峰谷分时计费、prompt 结构稳定性选型判据
- [[Prompt-Cache系列01：两代缓存框架对比]] — 两代框架总对照、缓存位置与路由、Redis 之问
- [[Prompt-Cache系列02：显式断点与Cache-Write计费]] — 断点槽位规则、计费公式与 break-even、诊断工具
- [[Prompt-Cache系列03：Luna图文缓存实测]] — 1,899 次请求实测、Gotcha #1 多模态复刻、Chat API 异常定性
- [[Codex-Desktop系列07：用Jev做模型与推理强度路由]] — 缓存切换总账算例、任务级绑定与保持/冷却参数、同回合缓存复用实测、SSE 观察器读 usage

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 prefix-caching `part-of` llm-serving｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 c6b65844
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜去掉关系 prefix-caching `contrasts` distributed-training-parallelism｜—｜退役关系 [[prefix-caching]] `contrasts` [[distributed-training-parallelism]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 5bc078b0
