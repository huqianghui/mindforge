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

### Claim: Inference Routing 是两层路由——网关只负责找到 InferencePool，具体发给哪个 Pod 由 EPP 按 KV cache、LoRA、队列深度决定；它本身就是一个标准化的 ext_proc 扩展
- **ID**：inference-routing-c01
- **来源**：[[agentgateway的定位与扩展机制]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 普通负载均衡只看连接数或轮询，不知道哪台机器持有这段前缀的缓存、加载了哪个 LoRA；EPP 把这些推理侧状态带进选路，和 [[llm-serving]]"编排层守住缓存命中"一致。（2026-12-13 自 [[llm-serving]] 搬入，原文与置信度不变）

### Claim: AGC 推理网关托管的是入口那一半——L7 入口、WAF 和 BBR 归 Azure，InferencePool、EPP、模型 Pod 和 GPU 节点池归自己；只有 HTTPRoute 的 backendRef 指向 InferencePool 才调用 EPP，同一组 Pod 挂在普通 Service 后面就是普通负载均衡
- **ID**：inference-routing-c02
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-13
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-13 核对一致——依据：Microsoft Learn《Application Gateway for Containers - Inference gateway》"Building blocks"节（"Application Gateway for Containers provides the first part and a managed body-based routing processor. You provide the InferencePool and the endpoint picker in your cluster."）与"How Application Gateway for Containers uses inference resources"节（"Routes that target Kubernetes Service backends don't invoke the EPP … even when the Service selects the same model server pods."）https://learn.microsoft.com/en-us/azure/application-gateway/for-containers/inference-gateway

> 一次请求四步：客户端发 OpenAI 兼容请求 → BBR 读请求体 `model` 字段写进 `X-Gateway-Model-Name`，HTTPRoute 按它选 pool → AGC 经 EPP 协议问该 pool 的 EPP → 转发到选中的 Pod。社区方案里 BBR 是要自己部署、扩缩、打补丁的一层 payload processor，AGC 把它做进了网关。取不到模型名时直接拒绝，不会悄悄发到别的模型（Learn 原文："favors correctness"）。网关和 EPP 本身不需要 GPU。

### Claim: AGC 的 BBR 只读请求体前 8KB——`model` 放在开头时 100KB 以上的请求体也能正常路由，放在 8KB 之后请求被丢弃，缺 `model` 返回 400；客户端构造请求要把 `model` 放在最前面
- **ID**：inference-routing-c03
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-13
- **置信度**：0.6
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-13 待定——依据：Learn 公开页只写了"取不到模型名就拒绝"，8KB 窗口、400 状态码和 100KB 请求体的结果来自 AGC 团队 preview 阶段的边界测试，公开文档未列出；GA 前可能变化

> 读到模型名就不再往下读，体积变大没有带来性能下降。长 prompt 在前、`model` 在后的请求体会被拒，这在自己拼 JSON 的客户端里很容易出现。多个 InferencePool 服务不同模型时，BBR 按模型名分流到各自的 pool。

### Claim: Gateway API Inference Extension 从 v1.6 起只保留规范——InferencePool API、EPP 协议、一致性测试和轻量参考实现 LWEPP；完整功能的 EPP、InferenceObjective、InferenceModelRewrite、EndpointPickerConfig 与 BBR 移到 llm-d，旧 `v1alpha2` 资源要装 llm-d 的 CRD 重建
- **ID**：inference-routing-c04
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-13
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-13 核对一致——依据：Learn 同页"Changes in Gateway API Inference Extension v1.6"表（InferenceObjective → `llm-d.ai/v1`，InferenceModelRewrite → `llm-d.ai/v1alpha2`，InferencePool `inference.networking.k8s.io/v1` 不变）与"Endpoint picker implementations"表（LWEPP 用于一致性测试与协议验证，不含打分插件、flow control）；Limitations 节要求三方 CRD 版本对齐

> 部署上的两个后果：要按 KV cache、队列深度、前缀缓存打分和按优先级排队，EPP 就选 llm-d router，LWEPP 只用来验证网关、pool 和模型服务接通没有；AGC、Inference Extension、llm-d 三方各自发版，清单要和集群里装的 CRD 对上。每个 InferencePool 对应一个 EPP，llm-d router 通常按 pool 用 Helm 装，一次建出 InferencePool、EPP 和它的配置。

### Claim: EPP 在每个请求的关键路径上，默认 FailClose——EPP 不响应时网关拒绝请求；FailOpen 保住可用性，但缓存亲和、优先级和模型名改写失效，用了 InferenceModelRewrite 的 pool 会把原始模型名打到模型服务上
- **ID**：inference-routing-c05
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-13
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-13 核对一致——依据：Learn 同页"Failure behavior"节（"FailClose is the default."；FailOpen "loses EPP behaviors such as cache affinity, priority, and model rewrites until the EPP recovers"；InferenceModelRewrite 下"Ensure the model servers can serve that name, or use FailClose"）与"Operational considerations"节（"Size and monitor it like a critical application component, and run more than one replica for production pools."）

> EPP 不是旁路的指标系统，要按关键组件对待：生产 pool 跑多个副本、盯健康状态。选 FailOpen 还是 FailClose 取决于这个 pool 更看重可用性还是"必须经过选路决策"；做了模型名映射的 pool，要么让模型服务也认原始名字，要么保持 FailClose。

### Claim: EPP 按加权打分选副本、用饱和检测把忙的 Pod 排除在外——AGC preview 测试里运行请求数权重 2、KV cache 与队列各权重 1，把一个副本灌到饱和后，探测请求全部落到空闲副本；前缀缓存命中、LoRA、按 SLO 路由在 AGC 上还没有验证数据
- **ID**：inference-routing-c06
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-13
- **置信度**：0.6
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-12-13 待定——依据：打分插件种类（prefix-cache affinity、queue depth、KV cache utilization、active requests）与饱和检测由 Learn"Endpoint picker implementations"表确认；权重、阈值和测试结果来自 AGC 团队 preview 测试（Inference Extension v1.4.0，拆分之前），非作者本人实测，公开文档未列

> 测试做法：两个刻意压小容量的 vLLM 副本（`--max-num-seqs 4`、`--gpu-memory-utilization 0.15`，A10），在容器里直接往其中一个灌请求、不经 EPP，再从网关发探测请求。热 Pod 运行 4 个、KV cache 20%、排队 16，冷 Pod 全 0；饱和阈值为排队数 > 1 或 KV cache > 50%，max-score-picker 每次都选冷 Pod。EPP 约每 15 秒抓一次模型服务指标。"同一会话发回持有 KV cache 的副本"这条在 AGC 上不能当成已验证能力写进方案，见 [[prefix-caching]]。

### Claim: 挂上 InferencePool 的路由会失去一批 Service 后端的网关能力——公开文档列出的是 JWT 校验（AuthPolicy）不可用；preview 阶段健康探测、gRPC 路由、会话亲和与路由超时、HTTPRoute 的 timeout / retry、端到端 TLS、负载均衡策略也都不扩展到 InferencePool
- **ID**：inference-routing-c07
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-13
- **置信度**：0.65
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-13 部分核对——依据：Learn 同页 Limitations 节只列了 JWT（"JWT validation defined by an AuthPolicy isn't currently supported on routes whose backend is an InferencePool."）、只管自托管模型、CRD 版本对齐三条；其余六项来自 AGC 团队 preview 测试，公开页未列，GA 前可能变化。Learn"Operational considerations"另有"Validate streaming behavior when testing end-to-end latency and timeout settings"

> 原因大多是"选路交给了 EPP"：InferencePool 后端默认视为健康，会话行为和负载均衡由 EPP 决定。落到方案上四点：长时间的 SSE 没有路由级超时可调，客户端和模型服务两边各设超时，端到端测试专门验证流会不会被 Envoy 默认超时切断；健康判断交给 EPP 和 Pod 的 readiness，readiness probe 要真实反映模型加载完成；网关到 Pod 这一段做不了端到端 TLS，合规要求要在集群网络层另想办法；身份校验放在更前一层或交给应用。

### Claim: 按负载选副本的收益在尾部——AGC preview benchmark 中 EPP 路由的 p95 首 token 时间比 Service 轮询低 54%，中位数只低 4%，吞吐持平；这是 3B 小模型、3 张 A10、最高 15 req/s、共 90 秒的低负载测试，测到的主要是避开忙副本，不是前缀缓存亲和
- **ID**：inference-routing-c08
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-13
- **置信度**：0.5
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-12-13 待定——依据：转引 AGC 团队 preview 数据（inference-perf；Qwen2.5-3B-Instruct、vLLM、3 台 NV36ads_A10_v5、5/10/15 req/s 各 30 秒、两种路由各 900 请求），非作者实测，未公开发布；未写明 EPP 启用了哪些 scorer

> TTFT 中位数 69.9ms 对 73.0ms，p95 94.8ms 对 205.9ms：轮询不看负载，总有请求排到正忙的 Pod 后面，EPP 绕开了这部分排队。整体请求延迟各分位低 7%~8%，每输出 token 时间 p99 低 28%；每秒 token 数只差 0.3%——GPU 总算力没变，路由只是把活分得更均匀；两边各 4 个失败，都是输入超过 `max-model-len`，与路由无关。至少说明多出 EPP 这一跳没有让延迟变差。负载更高、上下文更长、多轮共享前缀多的场景，这组数据回答不了；读数方法见 [[throughput-latency-operating-point]]。

### Claim: 推理路由只管 Kubernetes 上自托管的多副本模型——路由到 Azure OpenAI、Foundry 这类托管端点不在范围内，归 AI Gateway / APIM；只有一两个副本或模型全在云上，用不上 EPP
- **ID**：inference-routing-c09
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-13 核对一致（范围部分）——依据：Learn 同页 Limitations 首条（"Routing directly to public or managed model provider endpoints is outside the scope of this integration."）；网关选择的三分支是作者的方案判断

> 三种情形：模型自托管在 AKS、多副本、入口想要托管的 L7 和 WAF，选 AGC 推理网关；同一网关还要代理 MCP、A2A，或集群不在 AKS 上，选 agentgateway 这类自部署网关，它同样能接 InferencePool 和 EPP；只有一两个副本或模型全在云上，普通负载均衡或 [[ai-gateway]] 就够。

## 冲突与演进

- 2026-12-13：/extract-knowledge 独立建页（候选自 12-10 harvest，slug 沿用 `inference-routing`）。[[llm-serving]] 的"Inference Routing 是两层路由"一条原文搬入；新增 8 条来自《AGC 推理网关：托管边界与实测》。Learn 公开页逐节核对：托管边界、v1.6 拆分、FailClose 默认值、JWT 限制、托管端点不在范围内一致；BBR 8KB、六项 preview 能力限制、EPP 打分权重与 benchmark 来自 AGC 团队 preview 测试，公开页未列，置信度按此压低。产品名 AGC、llm-d、vLLM、BBR 作别名或证据，不单独建页。

## 关联概念

- [[llm-serving]] — `part-of` 多副本推理服务的流量入口一层：在引擎之前决定请求落到哪个副本
- [[prefix-caching]] — `uses` EPP 的前缀缓存亲和打分，让共享前缀的请求回到持有缓存的副本
- [[ai-gateway]] — `contrasts` 推理路由在自托管副本之间选 Pod，AI 网关在模型与供应商之间选端点、管会话与限流
- [[model-routing]] — `contrasts` 模型路由选用哪个模型，推理路由在同一模型的副本之间选落点
- [[throughput-latency-operating-point]] — `uses` benchmark 读数要看负载档位与分位数

## 来源日记

- [[agentgateway的定位与扩展机制]] — InferencePool、EPP、ext_proc 的调用流程与按 KV cache 选副本的道理
- [[AGC推理网关：托管边界与实测]] — AGC 托管边界、BBR、v1.6 拆分、EPP 调度验证与失败模式、失去的能力、benchmark
