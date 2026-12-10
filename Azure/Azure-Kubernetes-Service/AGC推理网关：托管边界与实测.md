---
title: AGC 推理网关：托管边界与实测
created: 2026-12-10
tags:
  - aks
  - application-gateway-for-containers
  - inference-gateway
  - gateway-api-inference-extension
  - llm-d
  - llm-serving
description: Application Gateway for Containers 的推理网关（preview）实现了 Kubernetes 社区的 Gateway API Inference Extension。Azure 托管 L7 入口、WAF 和按请求体取模型名的 BBR，InferencePool 与 EPP 由自己部署在集群里，BBR 只读请求体前 8KB，model 字段要放在前面；v1.6 起完整的 EPP 移到了 llm-d。EPP 默认 FailClose，挂上 InferencePool 的路由不能用健康探测、会话亲和、超时重试、端到端 TLS 和 JWT 校验。一组 3 张 A10、低负载下的对比测试里，EPP 路由的 p95 首 token 时间比 Service 轮询低 54%，中位数只低 4%，吞吐持平。
---

# AGC 推理网关：托管边界与实测

在一个客户的自托管推理方案里查文档时，我注意到 Application Gateway for Containers（AGC）多了一个推理网关，目前是 preview。它实现的是 Kubernetes 社区的 [Gateway API Inference Extension](https://gateway-api-inference-extension.sigs.k8s.io/)：网关按 HTTPRoute 找到一个 InferencePool，再问这个 pool 的 Endpoint Picker（EPP）该发给哪个 Pod。这套机制和为什么要按 KV cache、队列深度选副本，在 [agentgateway 的定位与扩展机制](../../Notes/AI/agent/agent-gateway/agentgateway的定位与扩展机制.md) 里写过，这里不再重复，只记 AGC 这一版自己的东西：托管到哪一步、版本怎么拆、EPP 出问题时怎么办、挂上 InferencePool 后哪些能力用不了，以及一组实测数据。

## 托管的是哪一半

![AGC 推理网关的托管边界与请求流程|900](../../asset/agc-inference-gateway-architecture-2026-12-10.png)

*图源：[Application Gateway for Containers - Inference gateway](https://learn.microsoft.com/en-us/azure/application-gateway/for-containers/inference-gateway)（Microsoft Learn）*

图中间那条虚线就是管理边界。左边归 Azure：L7 入口、WAF，以及 body-based router（BBR）；右边归自己：InferencePool 这个 CRD、EPP 的 Deployment、模型服务 Pod 和 GPU 节点池。

一次请求分四步：

1. 客户端发 OpenAI 兼容的请求，比如 `POST /v1/completions`，AGC 的 listener 接住；
2. BBR 读请求体里的 `model` 字段，写进 `X-Gateway-Model-Name` 头，HTTPRoute 按这个头选 InferencePool；
3. AGC 通过 EPP 协议问这个 pool 的 EPP，EPP 看各副本的负载和缓存情况，返回一个 Pod；
4. AGC 把请求转给这个 Pod，响应原路返回。

BBR 托管这一点比较实在。社区方案里 BBR 是要自己部署、扩缩、打补丁的一层 payload processor，AGC 把它做进了网关。取不到模型名时，AGC 直接拒绝请求，不会悄悄发到别的模型上去。

AGC 团队在 preview 阶段对 BBR 做过几组边界测试，有两条直接影响客户端怎么构造请求：

- **请求体里没有 `model` 字段**，指向 InferencePool 的请求返回 HTTP 400。
- **BBR 只看请求体的前 8KB**。`model` 放在开头时，超过 100KB 的请求体也能正常路由，读到模型名就不再往下读，体积变大没有带来性能下降；`model` 放在一大段内容之后、超出 8KB 的位置，请求会被丢弃。长 prompt 在前、`model` 在后的请求体会被拒，客户端要把 `model` 放在前面。

多个 InferencePool 分别服务不同模型时，BBR 按模型名写入 `X-Gateway-Model-Name`，请求能正确分到各自的 pool。

还有一个容易忽略的触发条件：**只有 HTTPRoute 的 backendRef 指向 InferencePool 时才会调用 EPP**。如果同一组模型 Pod 也挂在一个普通 Service 后面，走 Service 的那条路由就是普通负载均衡，不会有任何推理相关的行为。

## v1.6 之后规范和实现分开了

从 v1.6 开始，Gateway API Inference Extension 只保留规范本身：InferencePool API、EPP 协议和一致性测试。具体实现搬到了 [llm-d](https://github.com/llm-d/llm-d-router)：

| 组件 | v1.6 之前 | v1.6 及之后 |
|---|---|---|
| InferencePool | Inference Extension（`inference.networking.k8s.io/v1`） | 不变 |
| 完整功能的 EPP | Inference Extension | llm-d router |
| InferenceObjective、InferenceModelRewrite | Inference Extension（`v1alpha2`） | llm-d router（`llm-d.ai`） |
| BBR | Inference Extension | llm-d 的 payload processor；AGC 自带托管版 |
| 轻量 EPP（LWEPP） | 无 | Inference Extension，作为参考实现 |

对部署的影响有两点：

- **EPP 选 llm-d router**。按前缀缓存、队列深度、KV cache 占用打分，饱和检测，按优先级排队和丢弃，模型名改写，这些都在 llm-d router 里。LWEPP 只做最简单的端点选择，用来验证网关、pool 和模型服务接通没有。
- **CRD 版本要对齐**。以前用 `inference.networking.x-k8s.io/v1alpha2` 建的 InferenceObjective 和 InferenceModelRewrite，要装 llm-d 的 CRD，按新的 API 版本重建。AGC、Inference Extension、llm-d 三者各自发版，清单要和集群里装的 CRD 对上。

每个 InferencePool 对应一个 EPP。llm-d router 通常按 pool 用 Helm 装，一次把 InferencePool、EPP 和它的配置一起建出来。

AGC 团队的 preview 测试是在 Inference Extension v1.4.0 上做的，也就是拆分之前，EPP 用的还是 Inference Extension 自带的实现。

## EPP 的调度是怎么验证的

EPP 会不会真的避开忙的 Pod，AGC 团队用两个刻意压小容量的 vLLM 副本验证过（`--max-num-seqs 4`、`--gpu-memory-utilization 0.15`，A10 GPU）。做法是在容器里直接往其中一个 Pod 灌请求、不经过 EPP，把它压到饱和，再从网关发探测请求，看 EPP 选哪个。

这次配置的打分插件和权重：

- **running-requests-size-scorer**（权重 2，起主导作用）：热 Pod 正在跑 4 个请求，已到上限；冷 Pod 是 0。
- **kv-cache-utilization-scorer**（权重 1）：热 Pod 的 KV cache 占用 20%，冷 Pod 0%。
- **queue-scorer**（权重 1）：热 Pod 排队 16 个，冷 Pod 0 个。
- **max-score-picker**：取分数最高的端点，所有探测请求都选了冷 Pod。
- **饱和检测**：阈值是排队数大于 1 或 KV cache 占用超过 50%，热 Pod 排队 16 个，被判为饱和，EPP 没有再往它上面发。

EPP 大约每 15 秒抓一次模型服务的指标，路由跟着实时的负载差异走；灌的请求跑完后，两个 Pod 都回到了 0 运行、0 排队的状态。

**还没有测的场景**：前缀缓存命中、LoRA adapter、按 SLO 的延迟路由，这三项在 preview 的测试计划里都没有排上。agentgateway 那篇讲的"同一会话发回持有 KV cache 的副本"，目前在 AGC 上还没有验证数据。

## EPP 在请求路径上

EPP 不是旁路的指标系统，每个请求都要等它返回才能转发，所以要按关键组件来对待：生产环境跑多个副本，盯着它的健康状态。网关和 EPP 本身不需要 GPU。

EPP 不可用时有两种处理方式，配在 InferencePool 的 `endpointPickerRef` 上：

- **FailClose（默认）**：EPP 不响应，网关直接拒绝请求。
- **FailOpen**：退回普通的端点选择，服务不中断，但缓存亲和、优先级和模型名改写都会失效，直到 EPP 恢复。

> [!WARNING]
> 用了 InferenceModelRewrite 把对外的模型名映射成实际加载的模型时，FailOpen 下绕过 EPP 的请求会带着原始模型名到达模型服务。模型服务不认这个名字就会出错，这种 pool 要么让模型服务也能服务原始名字，要么保持 FailClose。

## 挂上 InferencePool 后用不了的能力

这一节对做方案最有用。AGC 原本对 Service 后端提供的不少能力，在 preview 阶段不会扩展到 InferencePool 后端：

| 能力 | 状态 | 原因 |
|---|---|---|
| 健康探测（Health Check Policy）、后端健康状态与指标 | 不支持 | InferencePool 后端默认视为健康，用哪个端点由 EPP 决定 |
| gRPC 路由 | 不支持 | gRPC route 不能指向 InferencePool |
| 会话亲和、路由超时（RoutePolicy） | 不允许挂载 | 会话行为由 EPP 决定 |
| HTTPRoute 的 timeout 和 retry | 不支持 | AGC 没有实现 |
| BackendTLSPolicy、端到端 TLS | 不支持 | 只作用于 Service |
| 负载均衡策略、slow start（BackendLoadBalancingPolicy） | 不允许挂载 | 选择逻辑由 EPP 决定 |
| JWT 校验（AuthPolicy） | 不支持 | 公开文档列出的限制 |

落到方案上：

- **长时间的流式响应没有路由级超时可调**。AGC 的 Envoy 层有一套默认的超时和重试，只是不能在 HTTPRoute 上改。客户端和模型服务两边要各自设好超时，端到端测试时要专门验证 SSE 会不会被默认超时切断。
- **健康判断交给了 EPP 和 Pod 的 readiness**，模型服务的 readiness probe 要能真实反映模型是否加载完成。
- **网关到模型 Pod 这一段做不了端到端 TLS**，合规上有要求的，要在集群网络这一层另想办法。
- **身份校验不能放在这条路由上**，要么放在更前面的一层，要么交给应用自己。

另外，它只管自托管在 Kubernetes 上的模型。要路由到 Azure OpenAI、Foundry 这类托管端点，不在这个集成的范围里，这部分由 AI Gateway 或 APIM 负责，分工见 [Agent 基础设施系列 05](../../Notes/AI/agent/agent-platform/Agent基础设施系列05：完整Agent方案的三条路线.md)。

## 一组 benchmark

这组对比也是 AGC 团队在 preview 阶段做的，用的是 Inference Extension 项目自己的压测工具 [inference-perf](https://gateway-api-inference-extension.sigs.k8s.io/performance/benchmark/)，对比两种路由：经网关和 EPP 的推理网关路由（IGW），以及普通 Kubernetes Service 的轮询。

- **模型**：Qwen/Qwen2.5-3B-Instruct，vLLM
- **GPU**：3 台 NV36ads_A10_v5
- **负载**：5、10、15 req/s 三档，每档 30 秒，两种路由各 900 个请求

![首 token 时间分位数对比|900](../../asset/agc-inference-gateway-ttft-2026-12-10.svg)

几项结果：

- **首 token 时间（TTFT）的差距在尾部**。中位数 69.9ms 对 73.0ms，只差 4%；p95 是 94.8ms 对 205.9ms，低了 54%。轮询不看负载，总有请求排到正忙的 Pod 后面；EPP 绕开了这些 Pod，省下的正是这部分排队时间。
- **整体请求延迟各分位都低 7%~8%**，每个输出 token 的时间在 p99 上低 28%。
- **吞吐持平**，每秒 token 数只差 0.3%。GPU 总算力没变，路由只是把活分得更均匀。
- **失败数相同**，各 4 个，都是输入超过了 `max-model-len`（4096 token），和路由无关。

这组数据的适用范围要看清楚：3B 的小模型、3 张卡、最高每秒 15 个请求、总共 90 秒，属于低负载、短时间的测试；单一模型，没有 LoRA，也没有专门构造共享前缀的多轮对话，测到的主要是按负载选副本的收益。这组结果没有写明 EPP 开了哪些 scorer。负载更高、上下文更长、多轮对话多的场景，前缀缓存亲和会起多大作用，这组数据回答不了。

不过它至少说明一件事：多出 EPP 这一跳没有让延迟变差，均值和中位数反而都更低。

规模方面还没有数据。AGC 对普通 Service 后端跑过 100 个 Service、10000 个端点的配置更新延迟测试；推理网关这边计划扩展到约 200 条 HTTPRoute，分别测控制面的配置下发延迟、EPP 这一跳本身的开销，以及开关 BBR 前后的延迟差，目前都还在计划阶段。

## 什么时候用它

- **模型自托管在 AKS 上、有多个副本，入口想要托管的 L7 和 WAF**，不想自己运维一层网关，AGC 推理网关正合适。
- **同一个网关还要代理 MCP、A2A，或者集群不在 AKS 上**，agentgateway 这类自己部署的网关更合适，它同样能接 InferencePool 和 EPP。
- **只有一两个副本，或者模型全在云上**，普通负载均衡或 AI Gateway 就够了，用不上 EPP。

## 相关阅读

- [agentgateway 的定位与扩展机制](../../Notes/AI/agent/agent-gateway/agentgateway的定位与扩展机制.md)——InferencePool、EPP、ext_proc 的调用流程，以及按 KV cache 路由的道理
- [Agent 基础设施系列 05：完整 Agent 方案的三条路线](../../Notes/AI/agent/agent-platform/Agent基础设施系列05：完整Agent方案的三条路线.md)——AI Gateway、APIM、AGC 各管哪一段
- [AKS Agent Runtime 系列 08：模型接入层](AKS-Agent-Runtime系列08：模型接入层.md)——沙箱里的 harness 怎么经网关调用模型

## 参考

- [Application Gateway for Containers - Inference gateway](https://learn.microsoft.com/en-us/azure/application-gateway/for-containers/inference-gateway)
- [Gateway API Inference Extension](https://gateway-api-inference-extension.sigs.k8s.io/)
- [Gateway API Inference Extension: Benchmark](https://gateway-api-inference-extension.sigs.k8s.io/performance/benchmark/)
- [llm-d router](https://github.com/llm-d/llm-d-router)
