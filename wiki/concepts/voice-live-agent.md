---
title: "Voice Live Agent"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - voice
  - agent
  - realtime
  - azure
aliases:
  - "Voice Live Agent"
  - "语音实时 Agent"
  - "Realtime Voice Agent"
related:
  - "[[voice-agent-build-approach]]"
  - "[[foundry-agent-type-selection]]"
  - "[[intelligent-dictation]]"
  - "[[viseme]]"
  - "[[end-of-turn-detection]]"
---

# Voice Live Agent

## 摘要

Voice Live Agent 是结合语音 I/O 与 LLM 推理能力的实时对话系统。当前存在两种主流架构：Cascaded Pipeline（STT + LLM + TTS 独立流式组件）和 End-to-End Native（单一多模态模型）。企业场景仍常用级联或混合式；端到端（Realtime S2S）已可用于生产但控制力较弱（2026-11-07 复核修订，原写"唯一生产可行架构仍是级联"）。低延迟的关键不是让单个组件更快，而是让它们重叠执行（streaming + pipelining）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[voice-live-agent-c01]] 两种主流架构——级联管线与端到端（待验证 · active）
- [[voice-live-agent-c03]] 语音不是"界面层"那么简单（待验证 · active）
- [[voice-live-agent-c05]] Voice Agent 的真正难点在 Agent 而非语音（待验证 · active）
- [[voice-live-agent-c06]] Azure Voice Live 是托管语音层——可挂 Realtime S2S、级联、混合式、BYOM 或 Agent（可用 · active）
- [[voice-live-agent-c07]] Voice Live API 采用 WebSocket + WebRTC 双通道架构（可用 · active）
- [[voice-live-agent-c08]] 要获得数字人最佳体验才需要 WebRTC——WebSocket-only 并非必然被淘汰（已验证 · active）
- [[voice-live-agent-c09]] Voice Live 独立成服务，Agent 是可选挂载的大脑之一（可用 · active）
- [[voice-live-agent-c10]] Voice Live 挂 Agent 是会话级绑定 + 服务端编排，不是 function call（可用 · active）
- [[voice-live-agent-c11]] 选型是一条光谱，延迟瓶颈在模型和工具而非 Voice Live 这层壳（待验证 · active）
- [[voice-live-agent-c12]] 数字人 avatar=云端神经视频合成 + viseme 时间轴 + WebRTC 推流——浏览器退化为显示器（可用 · active）
- [[voice-live-agent-c13]] 四种语音要求各有专属控制面——提示词表达表演意图、语音接口生成声音、声音自带的时间数据驱动嘴型（可用 · active）
- [[voice-live-agent-c14]] 延迟工程的治本/治体感二分——技术等待与感知等待分离；对话面端到端每轮 ≈5.6s、外部网关占 70%（已验证 · active）
- [[voice-live-agent-c15]] S2S 与混合式的真开关是 voice 配置字段而非模型选择——"架构决策降级为配置项"在输出侧再次上演（已验证 · active）
- [[voice-live-agent-c16]] 两类数字人头像=两条合成路线——video 素材回放 + viseme 神经渲染嘴部，photo 单图 + VASA-1 逐帧生成整头；session 构造必须按头像类型分支（可用 · active）
- [[voice-live-agent-c17]] session 字段三层归属与开轮/生成两关分离——Agent 模式下 create_response 从调节器退化为总闸（已验证 · active）
- [[voice-live-agent-c18]] Agent 的价值=交给它的内容决定权；重复回应=开轮关卡放行次数，与提示词无关——转写指纹排查法与 response.created 验证标准（已验证 · active）
- [[voice-live-agent-c19]] 脚本朗读的机制化——`pre_generated_assistant_message` 让 response 不调模型，读题从 prompt 约束变机制约束；模型是会话宿主与保险丝而非脑子；字与声是两层，旋钮不等于生效（已验证 · active）
- [[voice-live-agent-c20]] 数字人弱网表现的事实清单与两条 Azure 硬约束——Azure 已做码率自适应、静态杠杆只能建会话时定（bitrate，另有 resolution / crop / scene）、1080p 一帧解不出仍吃带宽、胖视频饿死同车音频、关画面保声音、上行自伤、UDP 封锁无画无声；`session.avatar.connect` 每会话一次与 avatar 创建速率限制决定"关画面立即、开画面冷却"（已验证 · active）
- [[voice-live-agent-c21]] Voice Live 的一组不一致是三条产品线的拼接缝——输入默认 24 kHz 是 Realtime 协议继承而非语音工程选择，WS 不收 Opus、WebRTC 模式不带 avatar 同一根源；对照 OpenAI Realtime 浏览器走 WebRTC Opus 弱网天然好，本方案更吃网络正因为数字人（可用 · active）
- [[voice-live-agent-c22]] 数字人走 Speech 的 avatar 配额而非 Voice Live 那张表，受两条独立限制——同时活跃 5（容量语言，关闭即释放）+ 每滚动 60 秒新建 3（限流语言，关闭不退还、窗口锚定创建时刻）；配额体系里没有可申请的 avatar 对象，Azure 侧观测不到被拒（已验证 · active）
- [[voice-live-agent-c23]] 给会话挂「大脑」有且只有三条路径——原生 `model=` 只认按 region 预部署的清单、BYOM 用 `profile` 选上游协议并随之定死直通或级联、Agent 三件套无 profile、架构由 agent 侧所选模型决定；"not supported in this region" 与 "Bring Your Own Model" 是两扇门而非矛盾（已验证 · active）
- [[voice-live-agent-c24]] 一个「模型」字段承载两种互不兼容的语义是 region 报错的根因——judge、打分、agent 底层模型都吃自有 deployment，唯独 Voice Live 原生 `model=` 不吃；修法是拆成「推理模型」与「语音会话模型」，而 realtime 能产文本却只走自己的 WS 协议，给拆分补上实测依据（已验证 · active）
- [[voice-live-agent-c25]] 数字人 WebRTC 建连失败的降级与 ICE 断开后的恢复都必须新建会话——`session.avatar.connect` 在 ICE 从未连通时再发同样被拒，"WebRTC connection is in connected state" 的意思是"本会话已 connect 过"而不是"ICE 连上了"；降级目标是新会话改 `output_protocol: websocket`（已验证 · active）
- [[voice-live-agent-c26]] 客户端防限流最容易犯三类错——本地账本窗口比服务端窄、账本只活在内存里跨不过刷新、把限流当成永久失败；限流应解析 Retry after 等满再试一次（可用 · active）
- [[voice-live-agent-c27]] 数字人配额是按生产形态定的，不是按开发形态——正常一次会话只花 1 次新建额度，开发时反复重开一分钟就能凑满；生产上真正的上限是同时在场 5 人，批量进场要排队（已验证 · active）
- [[voice-live-agent-c28]] 服务端看不到的限制只能自己量，但测量工具本身也要校准——用"等待结束的时刻"反推窗口会把 60 秒报成 69 秒，一个会报错数字的工具比没有工具更糟（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[cascaded-vs-e2e-voice-c01]] 端到端已可用于企业生产但控制力较弱——级联与混合式在多语言、自定义声音、interim response 上仍占优（可用 · active）
- [[foundry-agent-type-selection-c03]] Voice Live 与两类 Agent 的接法不同——Prompt Agent 按 agent 绑定（语音在外），Hosted Agent 可经 Responses / Invocations 协议直连，也可用 invocations_ws 把语音放进容器（可用 · active）
- [[voice-cascaded-pipeline-c01]] 低延迟关键在于组件重叠执行（待验证 · active）

**说明本页关联的 Claim**

- [[cascaded-pipeline]] `implements` 本页：[[voice-live-agent-c01]]
- 本页 `grounds` [[foundry-agent-type-selection]]：[[foundry-agent-type-selection-c03]]
- 本页 `uses` [[viseme]]：[[voice-live-agent-c12]]
- [[weak-network-adaptive-degradation]] `addresses` 本页：[[voice-live-agent-c20]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——冲突检测裁决：c23"Agent 三件套架构上是级联"改为"由 agent 侧所选模型决定"；c15 补 GPT-Live-1 弃用、迁 1.1
- 2026-12-28：/revalidate——复核 11 条（产品与服务 10、实测经验 1）：确认 7（c12、c17、c18、c19、c21、c24、c26）、修订 4（c13 TTS 例子改为 realtime 路线；c15 gpt-live-1 已上线但只给内置音色、删价格；c16 补 VASA-2、删价格；c23 BYOM 补齐四种 profile 与 GPT-Live profile）；待审区 11-29「四种语音要求」一条随之结案
- 2026-11-24：/revalidate 写回 11-22 loop-revalidate 提议（用户裁决）："双通道架构"一条修订——补 HTTP 信令与 `realtime/calls` 全 WebRTC 两种形态，数字人场景 WebRTC 只承载 avatar 下行。

- 2026-11-24：/extract-knowledge 厚度补抽 Voice Live 系列 13：新增实现层三类错、配额按生产形态定、自测工具要校准三条（第一到七节已在原 Claim）。
- 2026-08-30：注入数字人渲染三路线 Claim（动态SVG下篇 Inspector 实探），页面 active 证据回填。
- 2026-09-12：注入四种语音要求分层 + viseme 工程细节 Claim（Blender 系列04，官方文档核对）——"viseme 时间轴"Claim 获得跨域（DCC 渲染端）工程续证；计算位置判据归口新页 [[compute-locus-spectrum]]。
- 2026-09-16：注入 Voice Live 系列03 延迟工程 Claim（治本/治体感二分 + 端到端 5.6s/网关 70%）——"选型光谱与延迟瓶颈"Claim 获生产实测互证；对话轮次分解归口 [[turn-taking]]、首帧成本量化归口 [[compute-locus-spectrum]]、ICE 协议工程归口 [[realtime-protocol-selection]]。
- 2026-10-02：注入 Voice Live 系列09（脚本朗读机制化 / 模型是会话宿主 / 字与声两层）、系列12（弱网七条事实 + 两条 Azure 硬约束）、系列01 4.5 增补（三条产品线拼接缝）三条 Claim；09-24 Claim 的"传声筒绕不开模型"加修正注（response 不一定调模型）。ICE 协议层压成一条 Claim 归 [[realtime-protocol-selection]]（extract 曾自主建 ice-nat-traversal 页，用户裁决暂不建、撤回），弱网降级阶梯归口方法页 [[weak-network-adaptive-degradation]]，采样率与编解码技术细节归 [[speech-technology-stack]]。系列00 导读为主题地图不含新内容，不注入。
- 2026-10-04：注入 Voice Live 系列13（数字人配额与限流：两条独立限制 / 无可申请配额对象 / 按资源计）Claim；按系列12 2026-10-03 修订**更正 09-30 弱网 Claim 三处**——「约 20 秒速率限制」改为 60 秒窗口 3 次、「唯一杠杆 bitrate」改为另有 resolution / crop / scene.zoom、「静音期码率倒挂」作废。两个候选（`concurrency-vs-rate-limit` / `quota-object-vs-service-throttle`）单篇来源不建页，登记 HOLD。
- 2026-10-08：注入 Voice Live 系列14（三条模型接入路径 / profile=集成模式定直通或级联 / 推理模型与语音会话模型拆分）两条 Claim，第二条并入系列15 第七节 realtime 文本面实测；系列15 的 EoU 两种实现归口 [[end-of-turn-detection]]、realtime 可达性与路线结论归口 [[cascaded-vs-e2e-voice]]（10-05 已先注入 §5.1 voice 会话级补充）。
- 2026-10-16：注入 Voice Live 系列17 一条 Claim（降级与恢复都必须新建会话、`connected state` 提示的真实语义、降级到 `output_protocol: websocket`）。10-02 弱网 Claim 末尾的"UDP 封锁无画无声"仍成立（对 WebRTC 下发而言），但兜底不再只有"放弃 avatar"——数字人可改 WS 下发（[[realtime-protocol-selection]]）；端口钉死机制归口 [[ice-nat-traversal]]。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 4、待定 1、确认 1
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 2 条
- 2026-12-21：[[voice-live-agent-c20]] 按冲突 #1 更正第 ⑦ 条：UDP 被封时除了重建不带 avatar 的会话，还可先试 avatar 经 WebSocket 下发保留数字人（弱网表现待重测）

## 关联概念

- [[viseme]] — `uses` 数字人 video 头像的口型驱动信号与时间轴事件协议
- [[end-of-turn-detection]] — `uses` turn_detection 内可选的 EOU 子对象，判停精度的第二代/三代方法

- [[foundry-agent-type-selection]] — `grounds` Voice Live 组合方向为 Foundry Agent 类型选型提供依据
- [[cascaded-vs-e2e-voice]] — `grounds` 这个架构选型的上下文概念

## 来源日记

- [[Voice-Live系列01：Agent实现架构]] — 架构全景
- [[2026-04-06-企业级实时语音Agent]] — 企业级实践
- [[WebSocket与WebRTC深度对比]] — WebRTC 双通道架构
- [[Voice-Live系列02：解耦Agent-Service后的架构演进]] — 解耦后三种合作模式与选型光谱
- [[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]] — 降级与恢复必须新建会话、WS 下发数字人实测
- [[2026-10-14-周三]] — 诊断企业安全客户端下数字人无画无声
- [[Blender系列04：人物面试动画实战]] — 四种语音要求分层、两条 API 路线与 viseme 同步工程规则
- [[Voice-Live系列03：数字人出场延迟优化]] — 出场延迟分解与三层优化、对话轮次与外部网关实测
- [[Voice-Live系列09：脚本朗读的机制化]] — 脚本朗读机制化：`pre_generated` 三代路径、宿主模型、代码 / prompt / voice 三层分工、`voice.type` 硬约束
- [[Voice-Live系列12：数字人弱网表现]] — 数字人弱网实测：码率自适应、1080p 失效、胖视频饿死音频、关画面保声音、两条硬约束、客户网络基线
- [[Voice-Live系列01：Agent实现架构]] — 4.5.1 输入采样率 24 kHz 的来历、4.5.2 三条产品线拼接缝（2026-09-30 增补）
- [[Voice-Live系列02：解耦Agent-Service后的架构演进]] — 开放问题 12（会话时长上限备忘）/ 13（终端边界）
- [[Voice-Live系列00：导读]] — 系列导读：七张主题地图与已定决策速查（不含新内容，作系列入口）
- [[2026-09-30-周三]] — 系列09~12 与 00 成文、弱网落地与实测回填的当日记录
- [[Voice-Live系列13：数字人配额与限流]] — 数字人配额与限流：文档值 vs 实测值、并发 5 与新建 3 次/60 秒、为何没有可申请的 quota
- [[Voice-Live系列12：数字人弱网表现]] — 2026-10-03 修订：码率倒挂作废定稿、服务端可调字段清单更正（resolution / crop / scene.zoom）
- [[2026-10-03-周六]] — 系列13 成文与回链的当日记录
- [[Voice-Live系列14：模型接入的三条路径]] — 模型接入三条路径：原生清单按 region、BYOM profile 定直通或级联、推理模型与语音会话模型拆开
- [[Voice-Live系列15：realtime模型与数字人]] — realtime 与数字人：EoU 两种实现、文本驱动已验证、音频驱动证据边界、realtime 文本面只走 WS
- [[2026-10-05-周一]] — 系列14/15 成文的当日记录

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 voice-live-agent `grounds` cascaded-vs-e2e-voice；去掉关系 voice-live-agent `part-of` voice-agent-build-approach｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 d27198f2
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 voice-live-agent `extends` intelligent-dictation｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 d178dfeb
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[voice-live-agent]] `grounds` [[foundry-agent-type-selection]]｜—｜批准关系 [[voice-live-agent]] `grounds` [[foundry-agent-type-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d178dfeb
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[voice-live-agent]] `uses` [[end-of-turn-detection]]｜—｜批准关系 [[voice-live-agent]] `uses` [[end-of-turn-detection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d178dfeb
