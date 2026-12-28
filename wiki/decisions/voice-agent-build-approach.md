---
title: "语音 Agent 的构建方式"
created: "2026-11-08"
updated: "2026-11-24"
tags:
  - wiki
  - decision
  - voice
  - voice-live
  - foundry
decision_status: "active"
related_concepts:
  - "[[voice-live-agent]]"
  - "[[foundry-agent-service]]"
  - "[[copilot-studio]]"
  - "[[turn-taking]]"
  - "[[cascaded-pipeline]]"
related_methods:
  - "[[weak-network-adaptive-degradation]]"
---

# 语音 Agent 的构建方式

## 背景

要给一个 agent 加上声音（或者再加一张数字人的脸），微软栈里有好几条路：Foundry 托管的语音 agent、Hosted Agent 里自己调 Voice Live、直接调 Voice Live API，电话场景还有 Copilot Studio 的语音 agent，数字人场景还能给 Copilot Studio agent 自建前端。它们的差别不在"能不能说话"，而在**每一轮对话由谁控制**：什么时候开口、说哪句原文、何时打断、网络差时怎么降级。这张决策页按控制权从低到高排开这几条路，并给出电话与数字人两个特殊入口的判断。

级联、端到端与混合式的架构取舍另见 [[cascaded-vs-e2e-voice]]，三支柱的整体选型另见 [[microsoft-ai-pillars-selection]]。

## 选项分析

### 选项 A: Foundry 语音 agent（托管最多）

- **优势**：在 Foundry portal 里给 Prompt Agent 打开 Voice mode，直接配语言、音色、数字人和音频增强，几乎零代码；prompt、工具、知识、语音配置都跟着 agent 版本走；官方现在建议新语音场景优先用它（preview），自带电话与语音链路 tracing
- **劣势**：大脑在 agent 侧，每一轮说什么由 agent 决定，会话的 `instructions` 不可用；架构（realtime 或级联）由所选模型决定（现在是 `kind: voice` 的专用 agent 定义）
- **适用条件**："一个能对话的 agent 加上声音"，不需要逐轮介入

### 选项 B: Hosted Agent + Voice Live（自控大脑、托管容器）

- **优势**：planner、记忆、模型全部自控；容器内调 Voice Live，对外暴露 `invocations_ws`；Voice Live 现在可直连 Hosted Agent 的 Responses 与 Invocations 协议，也可在容器内用 `invocations_ws` 自带语音管线；电话走 Foundry 语音 agent 的电话通道（Teams Phone、Twilio，SIP 为预览）
- **劣势**：WebSocket 帧上限 1 MB、单连接约 30 分钟（收到 1001 后用同一 `agent_session_id` 重连，平台不重放丢失的帧），沙箱最高 2 vCPU / 4 GiB；重连与应用层续传要自己做
- **适用条件**：大脑必须自定义（自有框架、长期记忆、非微软模型），又想要托管的运行时

### 选项 C: 直接调 Voice Live API（自建，控制力最高）

- **优势**：每一轮都能介入——是否让模型回复、用 `pre_generated_assistant_message` 逐字朗读脚本、外部 judge 决定等待还是追问、WebRTC 失败降级为 WebSocket、弱网时关画面保声音；按会话选原生 `model=`、BYOM 或 agent 绑定，一个产品里可以混用
- **劣势**：prompt 与工具散在会话代码里；轮次控制本身是一门工程（判停、门控、脚本朗读、重复致谢都要自己处理）
- **适用条件**：业务要求控制每一轮——面试、考试、合规话术、脚本必须一字不差、需要外部判定

### 选项 D: Copilot Studio 语音 agent（电话入口）

- **优势**：DTMF、转人工、答录机检测、把上下文交给坐席都是现成的 topic 与设置；与 Dynamics 365 Contact Center 集成；同一份 real-time agent 配置可复用到数字消息渠道（preview）
- **劣势**：只在 Standard harness 上；与 D365 Contact Center 绑得紧；能调的轮次参数主要是语音灵敏度和静音检测；gpt-realtime 在 Global Standard 下可能在资源地域之外处理数据
- **适用条件**：已经有 D365 Contact Center、要的是标准 IVR

### 选项 E: Copilot Studio agent + 自建前端做数字人

- **优势**：复用一个已经配好知识、topics、Connector 的 Copilot Studio agent，只给它加一张脸
- **劣势**：前端要自己拼"Speech SDK 转写 → Copilot Studio agent → 实时 avatar 合成"三段，延迟最高；没有 semantic VAD、打断、过渡语；Copilot Studio 回复整段返回，avatar 要等完整文本；接不进 Voice Live 的 agent 绑定；匿名访客要走 Direct Line 且只适用于 Standard harness
- **适用条件**：展示型场景，已有成熟的 Copilot Studio agent，对延迟和打断体验不敏感

## 决策结论

- **选择**：先问"要不要逐轮控制对话"——
  - 不需要 → 选项 A（Foundry 语音 agent）；电话且有 D365 Contact Center → 选项 D
  - 需要、或"可能需要" → 选项 C（直接调 Voice Live API），会话层从一开始就按自控设计
  - 大脑必须自定义 → 选项 B，或在选项 C 里用 BYOM
  - 只是给已有 Copilot Studio agent 加张脸做展示 → 选项 E
- **理由**：托管程度越高，越早拿到可用的 demo，但每一轮的控制权越少；真实客户项目进入业务阶段后，几乎都会碰到"这一句必须原文""这一轮不能让模型自由发挥""网差要降级"，所以控制权才是分水岭
- **放弃理由**：不从托管的语音 agent 起步再迁出——POC 阶段觉得"托管够用"，后期从托管 agent 迁出的成本远高于前期直接按 API 设计会话层；不把数字人建在 Copilot Studio 上做产品级体验——三段拼接的延迟与打断能力撑不住
- **前提假设**：Foundry 语音 agent 里会话 `instructions` 不可用、每一轮由 agent 决定（2026-12-28 复核：原列的"Voice Live agent 绑定只认 Prompt Agent""Foundry 语音 agent 仍是级联"两条已不成立——Voice Live 可直连 Hosted Agent，语音 agent 的架构随所选模型；重评后选择不变，分流依据仍是要不要逐轮控制）；全双工模型（GPT-Live，已经由独立的 live 入口进入 Voice Live，GPT-Live-1 已标弃用、迁往 1.1）若补齐数字人、自定义音色等控制面，轮次控制的大部分工程会被模型吸收，需要重评

## 影响范围

- **受影响的概念**：[[voice-live-agent]]、[[turn-taking]]、[[foundry-agent-service]]、[[copilot-studio]]
- **受影响的概念与方法**：[[cascaded-pipeline]]、[[weak-network-adaptive-degradation]]

## 验证状态

- **验证方式**：语音项目按此判断选型，事后回填实际走了哪条、是否中途迁移
- **当前状态**：部分验证——一个数字人面试项目实际落在选项 C（会话全部走 model 模式，Voice Live 只当"一张嘴"，题目来自外部题源，追问由会话外的 judge 决定，Foundry agent 只在 Playground 里调指令）
- **验证证据**：[[Voice-Live系列14：模型接入的三条路径]]、[[Foundry-Agent与Copilot-Studio的选型]]

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[voice-agent-build-approach-c01]] 语音 agent 的构建方式按"每一轮由谁控制"排成梯度——Foundry 语音 agent、Hosted + Voice Live、直接调 Voice Live API，控制力递增、托管程度递减（可用 · active）
- [[voice-agent-build-approach-c02]] 一旦业务要逐轮控制，会话就要自己持有——"要不要逐轮控制"是最容易被低估的选型问题（待验证 · active）
- [[voice-agent-build-approach-c03]] 一个产品里多种构建方式并存是常态——自由对话的会话挂 agent，脚本化、强控制的会话只挂模型（可用 · active）
- [[voice-agent-build-approach-c04]] 电话入口单独看底座——有 D365 Contact Center、要标准 IVR 走 Copilot Studio 语音 agent，要自定义体验、模型或数据驻留走 Voice Live + ACS（可用 · active）
- [[voice-agent-build-approach-c05]] Copilot Studio 没有内置数字人——只能自建前端拼"转写 → agent → avatar"三段，适合展示、不适合产品级体验（可用 · active）
- [[voice-agent-build-approach-c06]] Hosted Agent 做语音有明确上限——帧 1 MB、单连接约 30 分钟、沙箱 2 vCPU / 4 GiB，要按重连协议设计（可用 · active）

**说明本页关联的 Claim**

- [[copilot-studio]] `contrasts` 本页：[[voice-agent-build-approach-c04]]、[[voice-agent-build-approach-c05]]
<!-- CLAIMS:END -->

## 关联概念

- [[voice-live-agent]] — `uses` 三种构建方式都建在 Voice Live 之上
- [[foundry-agent-service]] — `uses` 选项 A、B 是 Foundry 的两类 agent

## 关联方法

- [[cascaded-pipeline]] — `uses` 选项 B 的受管语音包装、以及选项 A 选了级联类模型时是级联（选项 A 的架构随所选模型）
- [[weak-network-adaptive-degradation]] — `uses` 选项 C 才能做弱网时关画面保声音的不对称降级

## 来源

- [[Foundry-Agent与Copilot-Studio的选型]] — 第 6.3、6.4、6.6 节与前期决策清单第 4、6 题
- [[Voice-Live系列14：模型接入的三条路径]] — 三条接入路径、一个产品里两种模式并存
- [[Voice-Live系列05：两类数字人头像]] — 数字人渲染来自 Azure Speech avatar

## 冲突与演进

- 2026-12-28：/revalidate——冲突检测裁决：与 cascaded-pipeline 的 uses 说明改为"随模型"；GPT-Live 前提改写为"已进入、仍缺控制面"，结论不变
- 2026-12-28：/revalidate——c02 含义修订：去掉"真实项目大多"的比例判断，改为"要逐轮控制就自己持有会话"（用户裁决），改理论与方法
- 2026-12-28：/revalidate——前提假设两条失效后重评：Voice Live 可直连 Hosted Agent（foundry-agent-service-c04 含义修订）、Foundry 语音 agent 架构随模型（voice-agent-build-approach-c01）；选项 A / B 描述按现行文档改写，决策结论不变，decision_status 保持 active
- 2026-12-28：/revalidate——复核 5 条：修订 2（c01 c04）、待定 1（c02）、确认 2（c03 c05）

## 修改记录

- 2026-12-23 14:44｜人工（用户裁决，Claude Code 执行）｜新增关系 voice-agent-build-approach `uses` cascaded-pipeline；去掉关系 voice-agent-build-approach `uses` voice-cascaded-pipeline｜—｜同义词合并：voice-cascaded-pipeline 并入 cascaded-pipeline，关联改指保留的节点｜校验 0f854700
- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 voice-agent-build-approach `constrains` turn-taking｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 220a616f
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[voice-agent-build-approach]] `uses` [[foundry-agent-service]]｜—｜批准关系 [[voice-agent-build-approach]] `uses` [[foundry-agent-service]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 220a616f
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[voice-agent-build-approach]] `uses` [[voice-live-agent]]｜—｜批准关系 [[voice-agent-build-approach]] `uses` [[voice-live-agent]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 220a616f
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[voice-agent-build-approach]] `uses` [[weak-network-adaptive-degradation]]｜—｜批准关系 [[voice-agent-build-approach]] `uses` [[weak-network-adaptive-degradation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 220a616f
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 voice-agent-build-approach `contrasts` copilot-studio｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 5d7fba3a
