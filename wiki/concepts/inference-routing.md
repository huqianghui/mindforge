---
title: "Inference Routing"
created: "2026-12-13"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - inference-routing
  - llm-serving
  - gateway-api-inference-extension
  - kubernetes
aliases:
  - "推理路由"
  - "推理网关"
  - "Inference Gateway"
  - "Gateway API Inference Extension"
  - "InferencePool"
  - "Endpoint Picker"
  - "EPP"
related:
  - "[[llm-serving]]"
  - "[[prefix-caching]]"
  - "[[ai-gateway]]"
  - "[[model-routing]]"
---

# Inference Routing（推理路由）

## 摘要

Inference Routing 指 Kubernetes 社区 Gateway API Inference Extension 定义的两层路由：网关按 HTTPRoute 找到一个 InferencePool，再按 EPP 协议问这个 pool 的 Endpoint Picker（EPP）该发给哪个 Pod；EPP 看各副本的运行请求数、排队深度、KV cache 占用和前缀缓存，决定落点。普通负载均衡只看连接数或轮询，不知道哪台机器正忙、持有哪段前缀的缓存，所以多副本自托管模型的尾部延迟主要输在"排到忙的副本后面"。

从 v1.6 起规范和实现分开：Inference Extension 只保留 InferencePool API、EPP 协议、一致性测试和轻量参考实现 LWEPP，完整功能的 EPP（打分插件、饱和检测、优先级排队、模型名改写）在 llm-d router。网关一侧有多家实现：agentgateway 这类自部署网关，以及 Azure 的 Application Gateway for Containers（AGC）推理网关（preview），后者托管 L7 入口、WAF 和按请求体取模型名的 BBR，InferencePool 与 EPP 仍由自己部署。EPP 在每个请求的关键路径上，挂上 InferencePool 的路由也会失去一批普通 Service 后端才有的网关能力，这两点是做方案时最需要提前说清的。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[inference-routing-c01]] Inference Routing 是两层路由——网关只负责找到 InferencePool，具体发给哪个 Pod 由 EPP 按 KV cache、LoRA、队列深度决定；它本身就是一个标准化的 ext_proc 扩展（可用 · active）
- [[inference-routing-c02]] AGC 推理网关托管的是入口那一半——L7 入口、WAF 和 BBR 归 Azure，InferencePool、EPP、模型 Pod 和 GPU 节点池归自己；只有 HTTPRoute 的 backendRef 指向 InferencePool 才调用 EPP，同一组 Pod 挂在普通 Service 后面就是普通负载均衡（可用 · active）
- [[inference-routing-c03]] AGC 的 BBR 只读请求体前 8KB——`model` 放在开头时 100KB 以上的请求体也能正常路由，放在 8KB 之后请求被丢弃，缺 `model` 返回 400；客户端构造请求要把 `model` 放在最前面（待验证 · active）
- [[inference-routing-c04]] Gateway API Inference Extension 从 v1.6 起只保留规范——InferencePool API、EPP 协议、一致性测试和轻量参考实现 LWEPP；完整功能的 EPP、InferenceObjective、InferenceModelRewrite、EndpointPickerConfig 与 BBR 移到 llm-d，旧 `v1alpha2` 资源要装 llm-d 的 CRD 重建（可用 · active）
- [[inference-routing-c05]] EPP 在每个请求的关键路径上，默认 FailClose——EPP 不响应时网关拒绝请求；FailOpen 保住可用性，但缓存亲和、优先级和模型名改写失效，用了 InferenceModelRewrite 的 pool 会把原始模型名打到模型服务上（可用 · active）
- [[inference-routing-c06]] EPP 按加权打分选副本、用饱和检测把忙的 Pod 排除在外——AGC preview 测试里运行请求数权重 2、KV cache 与队列各权重 1，把一个副本灌到饱和后，探测请求全部落到空闲副本；前缀缓存命中、LoRA、按 SLO 路由在 AGC 上还没有验证数据（可用 · active）
- [[inference-routing-c07]] 挂上 InferencePool 的路由会失去一批 Service 后端的网关能力——公开文档列出的是 JWT 校验（AuthPolicy）不可用；preview 阶段健康探测、gRPC 路由、会话亲和与路由超时、HTTPRoute 的 timeout / retry、端到端 TLS、负载均衡策略也都不扩展到 InferencePool（可用 · active）
- [[inference-routing-c08]] 按负载选副本的收益在尾部——AGC preview benchmark 中 EPP 路由的 p95 首 token 时间比 Service 轮询低 54%，中位数只低 4%，吞吐持平；这是 3B 小模型、3 张 A10、最高 15 req/s、共 90 秒的低负载测试，测到的主要是避开忙副本，不是前缀缓存亲和（可用 · active）
- [[inference-routing-c09]] 推理路由只管 Kubernetes 上自托管的多副本模型——路由到 Azure OpenAI、Foundry 这类托管端点不在范围内，归 AI Gateway / APIM；只有一两个副本或模型全在云上，用不上 EPP（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[prefix-caching-c13]] agent 负载下前缀缓存要靠编排层守住——Dynamo 这类分布式编排按会话把请求送到持有 KV 的 worker、按优先级排队、把关键前缀钉住不被 LRU 驱逐；agent 侧要随请求带上延迟敏感度、预估输出长度与缓存控制提示（可用 · active）

**说明本页关联的 Claim**

- [[ai-gateway]] `contrasts` 本页：[[inference-routing-c09]]
- 本页 `uses` [[prefix-caching]]：[[prefix-caching-c13]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 2 条：确认 2（c01 c09）
- 2026-12-13：/extract-knowledge 独立建页（候选自 12-10 harvest，slug 沿用 `inference-routing`）。[[llm-serving]] 的"Inference Routing 是两层路由"一条原文搬入；新增 8 条来自《AGC 推理网关：托管边界与实测》。Learn 公开页逐节核对：托管边界、v1.6 拆分、FailClose 默认值、JWT 限制、托管端点不在范围内一致；BBR 8KB、六项 preview 能力限制、EPP 打分权重与 benchmark 来自 AGC 团队 preview 测试，公开页未列，置信度按此压低。产品名 AGC、llm-d、vLLM、BBR 作别名或证据，不单独建页。

## 关联概念

- [[llm-serving]] — `part-of` 多副本推理服务的流量入口一层：在引擎之前决定请求落到哪个副本
- [[prefix-caching]] — `uses` EPP 的前缀缓存亲和打分，让共享前缀的请求回到持有缓存的副本
- [[model-routing]] — `contrasts` 模型路由选用哪个模型，推理路由在同一模型的副本之间选落点
- [[throughput-latency-operating-point]] — `uses` benchmark 读数要看负载档位与分位数

## 来源日记

- [[agentgateway的定位与扩展机制]] — InferencePool、EPP、ext_proc 的调用流程与按 KV cache 选副本的道理
- [[AGC推理网关：托管边界与实测]] — AGC 托管边界、BBR、v1.6 拆分、EPP 调度验证与失败模式、失去的能力、benchmark

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 inference-routing `part-of` llm-serving｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 9c0cf1b7
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[inference-routing]] `contrasts` [[model-routing]]｜—｜批准关系 [[inference-routing]] `contrasts` [[model-routing]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 9c0cf1b7
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[inference-routing]] `uses` [[throughput-latency-operating-point]]｜—｜批准关系 [[inference-routing]] `uses` [[throughput-latency-operating-point]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 9c0cf1b7
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 inference-routing `contrasts` ai-gateway｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 a6980ab5
