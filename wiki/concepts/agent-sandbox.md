---
title: "Agent Sandbox"
created: "2026-11-04"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - agent
  - agent-runtime
  - sandbox
  - kubernetes
  - security
aliases:
  - "Agent 沙箱"
  - "agent 执行沙箱"
  - "代码执行沙箱"
related:
  - "[[agent-runtime]]"
  - "[[agent-infra-three-layers]]"
  - "[[copilot-managed-runtime]]"
  - "[[credential-out-of-sandbox]]"
  - "[[actor-snapshot-scheduling]]"
  - "[[agent-session-control-plane]]"
  - "[[relationship-based-access-control]]"
  - "[[ai-gateway]]"
  - "[[reconciliation-loop]]"
  - "[[kata-containers]]"
  - "[[aca-sandboxes]]"
  - "[[harness-terminal-sandbox]]"
---

# Agent Sandbox（Agent 沙箱）

## 摘要

Agent 沙箱是 agent 执行模型生成的代码、或需要跨轮次保留文件与进程工作区时使用的隔离执行环境。一旦 agent 要跑 pandas、shell、测试或 Chromium，问题就从"模型答得好不好"变成"这段代码能碰到什么"。

沙箱可以拆成三件事来问：**墙有多厚**（隔离原语：Kata VM、gVisor、直接管理的 microVM）、**房间怎么分**（环境的分配与回收：模板、预热池、认领、归还）、**门怎么管**（出站与凭据：NetworkPolicy、egress 代理、凭据注入）。三件事分属不同组件，靠 `runtimeClassName` 这类窄接口衔接，不是几选一。它对应 [[agent-infra-three-layers]] 中 Runtime 层最下面两个子层。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-sandbox-c01]] 沙箱拆成三件事——隔离原语、环境的分配与回收、出站与凭据；Kata 与 agent-sandbox / OpenSandbox 是上下两层，只靠 runtimeClassName 衔接（待验证 · active）
- [[agent-sandbox-c02]] Kata 是"容器的接口、VM 的边界"——隔离单位是 pod；与 microVM 的真正区别是 VM 由 Kubernetes 管还是由沙箱系统直接管（可用 · active）
- [[agent-sandbox-c04]] 出站控制有两处静默失效——CNI 不支持时 NetworkPolicy 被忽略不报错；NetworkPolicy 只认 IP 与端口，放行 443 等于放行任意 HTTPS（可用 · active）
- [[agent-sandbox-c05]] 凭据不进沙箱、由沙箱外的中介在出站时注入——多个独立平台的同一做法；注入点仍在可信计算基内，且不等于不能滥用授权（可用 · active）
- [[agent-sandbox-c06]] 池化环境的归还策略决定会不会串号——多租户只能 Delete；池化 pod 不能按请求定制（可用 · active）
- [[agent-sandbox-c07]] 冷启动要拆开量——预热池、镜像预拉取、快照恢复解决的是不同段，"亚秒级"不能与冷拉镜像直接比（待验证 · active）
- [[agent-sandbox-c08]] 把 agent 本身和它执行的代码分开选粒度——受信的 agent loop 走轻粒度，不可信代码按执行次数借 VM 沙箱（适用范围：自写 loop 且不处理大量不可信内容；多租户编码 harness 见下一条）（可用 · active）
- [[agent-sandbox-c09]] 多租户平台上 harness 自身也当不可信——编码 harness 连同工具与工作区整个放进 Kata、沙箱内免确认运行；判断标准不按命令分，而按"内容是否由模型 / 不可信数据决定 + 能碰到什么"（待验证 · active）
- [[agent-sandbox-c10]] 沙箱与外部共享的四类东西处理方式完全不同——凭据不共享、身份绑"活的 Pod + 会话"、文件优先单向带版本复制、控制通道单向（待验证 · active）
- [[agent-sandbox-c11]] 出站只有一条路时，配置错误的结果是"卡住"而不是"泄露"——代价是排查不直观；先在沙箱里 curl 网关，超时是路径问题，401 / 403 是授权问题（已验证 · active）
- [[agent-sandbox-c12]] Kata 换的只是 containerd 下面的 shim，但 AKS 的 Kata 节点池是另一种节点镜像——不能在普通池上开启；RuntimeClass 名与 handler 名不同；混跑只能单向（已验证 · active）
- [[agent-sandbox-c13]] 沙箱底线要逐条验证并配对照组——不加出站策略的 Pod 能从 IMDS 取到节点 kubelet 身份的 Azure token；AKS 不会自动给 Kata 池打污点（已验证 · active）
- [[agent-sandbox-c15]] 撤销分两层生效、只挡之后的请求——授权层约 1.2 秒开始 403，网络层在 provider 下已无任何批准动作时约 3 秒移出白名单；放行中的请求不打断，做过的事撤不回（已验证 · active）
- [[agent-sandbox-c16]] 网关路由层的静态 provider 只能做只读——写操作和 Git smart-HTTP 要由懂协议的 provider 服务当执行点，再调同一个授权决策点（已验证 · active）
- [[agent-sandbox-c17]] 模型请求的授权看请求体里的 model——必须是批准清单里的部署名，别名、已部署未批准的部署、未知模型名一律 403；两种协议共用一份清单（已验证 · active）
- [[agent-sandbox-c18]] actor 与执行单元分离——pod 仍是执行单元，但不再是 agent 的部署、身份、生命周期单元（待验证 · active）
- [[agent-sandbox-c19]] 执行平面里再分三层——隔离、编排、访问；agent-sandbox 与 OpenSandbox 在编排层同类，OpenSandbox 多一层访问层并能架在 agent-sandbox 上，共三种用法（待验证 · active）
- [[agent-sandbox-c20]] 池化沙箱不套用服务端的隔离运行时配置——Pool 模板漏写 runtimeClassName 就静默跑成 runc，且宽松 toleration 会让它混跑在 Kata 节点上（已验证 · active）
- [[agent-sandbox-c21]] agent-sandbox 的默认值与领取代价——池里有货 2.7 秒、被领空或 Claim 带 env 就冷启动 23~30 秒；默认网络策略封内网段与 169.254 但连带解析不了集群服务（已验证 · active）
- [[agent-sandbox-c22]] 暂停语义两种——agent-sandbox 的 Suspended 只留 PVC、OpenSandbox 的快照保留整个 rootfs；预热池补货与暂停恢复抢同一份 Kata 容量（已验证 · active）
- [[agent-sandbox-c23]] 入站方向也有三道处理加一层网络策略，403、refused to connect、connection timeout 各对应一处——看报错就能定位卡在哪一道（已验证 · active）
- [[agent-sandbox-c24]] coding agent 身边同时有四种"沙箱"，墙的位置与归属完全不同、彼此不替代——harness 终端沙箱（本机策略级）、桌面应用内置 VM、厂商托管的云端沙箱、自己掌控的云上沙箱（可用 · active）
- [[agent-sandbox-c25]] 自己掌控的云上沙箱有两种用法——agent 在本机、只把命令送进去（墙只围住被送进去的那部分执行），或 agent 整个住进去（循环、工具调用、会话状态都在墙里，本机只是遥控器）（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[actor-snapshot-scheduling-c01]] actor 与执行单元分离——空闲时快照释放 worker、请求来了恢复到任意空闲 worker；要准备的 worker 数取决于同时在忙的 actor 数（可用 · active）
- [[agent-platform-c02]] 在 AKS 上自建 agent platform，是在 agent runtime 外面再补定义注册、agent 网关与企业目录——开源组件各补一块（agent-sandbox / OpenSandbox、agentgateway、OpenFGA、kagent、Nacos、Dapr），controller 语义校验、会话控制面与"协议到会话 API"的适配要自己写（待验证 · stale）
- [[aks-vs-aca-sandbox-c01]] ACA 是 Azure 上产品化程度最高的 agent 沙箱、AKS 是可控程度最高的——把"产品完整度"和"可靠性与治理"分开看，前者 ACA 领先，后者 ACA 还不能直接上生产（可用 · active）
- [[kata-containers-c04]] Kata 改变了容量与调试的算法——资源账按 VM 规格先占住：内存 limit 定死 VM 大小（不写 limit 时 v1 给 512Mi VM 且 cgroup 无上限），小数 CPU 向上取整；kubelet 的 port-forward 不通（可用 · active）
- [[relationship-based-access-control-c01]] 有效权限是三份声明的交集——应用申请 ∧ 资源 owner 批准 ∧ 平台发布，由控制器各自投影成一条关系元组，没有人直接写"有权限"（待验证 · active）

**说明本页关联的 Claim**

- [[actor-snapshot-scheduling]] `part-of` 本页：[[actor-snapshot-scheduling-c01]]、[[agent-sandbox-c18]]
- [[agent-harness]] `constrains` 本页：[[agent-sandbox-c09]]
- [[agent-in-sandbox-remote-control]] `implements` 本页：[[agent-sandbox-c25]]、[[agent-sandbox-c25]]
- 本页 `contrasts` [[harness-terminal-sandbox]]：[[agent-sandbox-c24]]
- 本页 `part-of` [[agent-runtime]]：[[agent-platform-c02]]
- [[aks-vs-aca-sandbox]] `belongs-to` 本页：[[aks-vs-aca-sandbox-c01]]
- [[credential-out-of-sandbox]] `part-of` 本页：[[agent-sandbox-c05]]
- [[harness-terminal-sandbox]] `contrasts` 本页：[[agent-sandbox-c24]]
- [[kata-containers]] `part-of` 本页：[[agent-sandbox-c01]]、[[agent-sandbox-c20]]
- [[relationship-based-access-control]] `constrains` 本页：[[relationship-based-access-control-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 6 条：修订 4（c02 c04 c06 c05）、确认 2（c24 c25）
- 2026-11-29：/extract-knowledge 收入 Agent 基础设施系列 09~15：新增"四种沙箱彼此不替代""自己的云沙箱两种用法"两条；AKS Pod Sandboxing 的细节归口新建的 [[kata-containers]]，ACA 归口 [[aca-sandboxes]]，终端沙箱归口 [[harness-terminal-sandbox]]，选型归口 [[aks-vs-aca-sandbox]]。
- 2026-11-23：/extract-knowledge 收入系列 14，新增"入站三道处理加网络策略"一条，与出站方向的排查判据成对。

- 2026-11-16：完备性补抽 [[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]]：新增"Kata 节点池是另一种节点镜像"一条，"容量与调试算法"一条补入调度与 cgroup 对账数据。
- 2026-11-16：/revalidate（漂移复核）——5 条确认、1 条修订：粒度光谱里 Agent Substrate 的代价由"pre-1.0"改为 1.0 GA 后的实际限制。
- `host-mediated-sandbox`（2026-10-29 HOLD）在本批出现两个非 Microsoft 低代码平台的同类实现，2026-11-04 复核后泛化为"凭据不进沙箱、出口注入"并入本页第五条 Claim，未单独建页。
- `actor-snapshot-scheduling` 单一项目来源，作为本页最后一条 Claim 收入（HOLD），等第二个实现出现再评估。
- 2026-11-14：AKS Agent Runtime 系列 01~09 注入。① `credential-out-of-sandbox` 与 `actor-snapshot-scheduling` 阈值满足、用户裁决升格独立页，本页两条 Claim 精简为指向；② 原「受信的 agent loop 走轻粒度」（0.65）与"多租户平台上 harness 也不可信"存在范围张力——前者默认 loop 受信，后者针对多租户编码 harness。不改写原条结论，给原条加适用范围，并另立一条（0.75，一个参考实现实测）；③ 新增沙箱与出站治理六条（卡住而非泄露、底线验证、权限交集、撤销两层、静态路由只读、模型按部署名授权）。
- 2026-11-15：本轮 /extract-knowledge 收入 AKS Agent Runtime 系列补充篇与 03 / 05 / 07 / 10 / 11 的改动：新增执行平面三层与三种用法、池化不套隔离配置、agent-sandbox 默认值与领取代价、两种暂停语义四条 Claim；三方交集归口新建的 [[relationship-based-access-control]]。
- 2026-12-21：重复 Claim agent-sandbox-c14 并入 [[relationship-based-access-control-c01]] 后删除
- 2026-12-21：重复 Claim agent-sandbox-c03 并入 [[kata-containers-c04]] 后删除
- 2026-12-21：重复 Claim aks-vs-aca-sandbox-c02 并入 [[agent-sandbox-c02]] 后删除

## 关联概念

- [[agent-runtime]] — `part-of` 执行平面：本页是 agent runtime 的隔离原语与沙箱编排两个子层
- [[agent-infra-three-layers]] — `part-of` Runtime 层的隔离原语与沙箱编排子层
- [[copilot-managed-runtime]] — `contrasts` 同为"沙箱只有一个受控出口"，前者是浏览器宿主中介（iframe + CSP + JSON-RPC），本页是 egress 代理注入凭据
- [[ai-gateway]] — `uses` 出站只剩一条路，路上的判断在网关
- [[reconciliation-loop]] — `uses` agent 网络策略由 operator 按平台登记调和生成，登记只在启动时读
- [[harness-terminal-sandbox]] — `contrasts` 本机上的策略级终端沙箱，不是 VM

## 来源日记

- [[Agent基础设施系列09：AKS-Pod-Sandboxing]] — AKS Pod Sandboxing 的两层开关、计算隔离边界、v1 与 v2（细节见 [[kata-containers]]）
- [[Agent基础设施系列10：ACA-Sandboxes]] — ACA Sandboxes 全貌（见 [[aca-sandboxes]]）
- [[Agent基础设施系列11：AKS与ACA的沙箱选型]] — Kata 与 microVM、决策树（见 [[aks-vs-aca-sandbox]]）
- [[Agent基础设施系列12：本地coding-agent调用ACA沙箱]] — 本地 agent 把命令送进沙箱
- [[Agent基础设施系列13：把coding-agent装进ACA沙箱]] — agent 整个住进沙箱
- [[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]] — 经 Agents window 交互式遥控
- [[Agent基础设施系列15：几种沙箱的区分]] — 四种沙箱与叠加规则
- [[AKS-Agent-Runtime系列01补充：Kata运行时与节点池]] — Kata 换的是哪一层、Kata 节点镜像、混跑单向、调度与 cgroup 的资源账
- [[2026-11-02-周一]] — Agent 基础设施系列 02/03 成文
- [[Agent基础设施系列02：Kubernetes上的Agent沙箱]] — 三件事拆解、Kata 规格与坑、agent-sandbox、OpenSandbox Pool 与 Credential Vault、选型、冷启动
- [[Agent基础设施系列03：kagent与Agent-Substrate]] — actor / worker 模型、快照范围、安全模型、运行粒度光谱与拆法
- [[2026-11-09-周一]] / [[2026-11-10-周二]] / [[2026-11-11-周三]] — AKS Agent Runtime 系列 01、02、04 成文与 PoC
- [[AKS-Agent-Runtime系列01：Sandbox之外的三个平面]] — 沙箱底线四条与对照组、IMDS kubelet token、Kata 池污点
- [[AKS-Agent-Runtime系列02：Harness放在沙箱内还是沙箱外]] — harness 不可信、两种拓扑、四类共享物、卡住而非泄露
- [[AKS-Agent-Runtime系列04：出站治理与逐请求授权]] — 权限交集、撤销两层、静态路由只读
- [[AKS-Agent-Runtime系列08：模型接入层]] — 模型请求按部署名授权
- [[AKS-Agent-Runtime系列14：让PoC能交给别人部署]] — 入口三道处理与网络策略、三种报错的定位、OpenSandbox dashboard 补放行
- [[GitHub-Copilot系列01：产品全景与竞争格局]] — 产品侧实例：Copilot session 默认跑在 GitHub 托管的隔离 micro-VM 云沙箱，关闭时存快照、可跨入口恢复
- [[AKS-Agent-Runtime系列03补充：沙箱后端agent-sandbox与OpenSandbox]] — 两个后端在 AKS 上的实测与三种组合

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 agent-sandbox `part-of` aca-sandboxes；去掉关系 agent-sandbox `part-of` agent-in-sandbox-remote-control｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 c49eda16
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 agent-sandbox `part-of` agent-infra-three-layers；批准关系 agent-sandbox `part-of` agent-runtime｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 c49eda16
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜批准关系 [[agent-sandbox]] `uses` [[ai-gateway]]｜—｜批准关系 [[agent-sandbox]] `uses` [[ai-gateway]]：沙箱出站经网关（2026-12-25 第三轮）｜校验 c49eda16
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-sandbox]] `contrasts` [[copilot-managed-runtime]]｜—｜批准关系 [[agent-sandbox]] `contrasts` [[copilot-managed-runtime]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c49eda16
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-sandbox]] `uses` [[reconciliation-loop]]｜—｜批准关系 [[agent-sandbox]] `uses` [[reconciliation-loop]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c49eda16
