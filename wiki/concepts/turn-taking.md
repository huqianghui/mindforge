---
title: "话轮转换（Turn-Taking）"
created: "2026-04-17"
updated: "2026-12-18"
tags:
  - wiki
  - concept
  - speech
  - voice-agent
  - realtime
  - conversation
aliases:
  - "话轮转换"
  - "Turn-Taking"
  - "话轮管理"
related:
  - "[[grapheme-to-phoneme]]"
  - "[[speech-technology-stack]]"
  - "[[voice-live-agent]]"
  - "[[end-of-turn-detection]]"
  - "[[computer-use]]"
---

# 话轮转换（Turn-Taking）

## 摘要

Turn-Taking（话轮转换）是语音 Agent 中"最被低估也最关键"的技术，决定了对话是否"自然"——什么时候该听、什么时候该说、什么时候该打断。它不等于端点检测（"用户停了我就说"），而是一个包含预测、决策和执行的复合机制。

在级联流水线架构中，Turn-Taking 是独立模块（可配置）；在端到端架构（如 GPT-4o Realtime）中，Turn-Taking 融合在模型内部，成为不可替换的内部能力。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[turn-taking-c01]] Turn-Taking 不等于端点检测（待验证 · active）
- [[turn-taking-c02]] 半双工范式下 Turn-Taking 是语音 Agent 的核心难题（待验证 · active）
- [[turn-taking-c03]] 端到端架构将 Turn-Taking 内化为模型能力（待验证 · active）
- [[turn-taking-c04]] 对话轮次延迟的首个生产实测分解——VAD 静音判定窗是每轮最大单项，话轮判停是决策参数而非技术延迟（已验证 · active）
- [[turn-taking-c05]] 全双工/半双工的两层判定——半双工卡在模型/对话层的轮次状态机，而非传输层（可用 · active）
- [[turn-taking-c06]] "端点之后"还有三个应用层判断——"该不该 response"拆成四问；两段式提交把判断延迟藏进用户自己的停顿里（可用 · active）
- [[turn-taking-c07]] "轮"有三种要分开——生成轮次（response）、对话历史里的 assistant 轮、语音轮（`turn_detection` 的 turn）；脚本朗读的 `pre_generated` 算前两种不算第三种；历史完整恰是模型漂移的原因，切回自由轮次要显式声明阶段切换（可用 · active）
- [[turn-taking-c08]] 打断（barge-in）在「音频走 WebSocket PCM」下行上服务端无可截断对象——Azure 在不到 1 秒内灌完整段音频并立刻 `completed`，`interrupt_response` / `auto_truncate` 空转，截断只能由客户端播放队列决定（已验证 · active）
- [[turn-taking-c09]] 截图式 computer use 是半双工在 GUI 域的翻版——"截图、思考、动作、再截图"就是轮次状态机；流式之后轮次判断内化进模型，用户一动鼠标就接管则意味着客户端有一条独立于模型的仲裁逻辑，与语音 barge-in 同构（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[speech-technology-stack-c06]] Semantic VAD 是 Azure 的独立能力，不是 GPT-4o 的内部能力；"Turn-Taking Policy 接口壳"的说法没有官方依据（可用 · active）
- [[speech-technology-stack-c09]] 检测器与策略开关的分离在 Voice Live schema 中显式化——"Semantic VAD 是 Turn-Taking Policy 接口壳"的生产级续证（可用 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[computer-use]]：[[turn-taking-c09]]
- [[voice-activity-detection]] `extends` 本页：[[speech-technology-stack-c09]]、[[turn-taking-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 4 条：修订 1（c05）、确认 3（c06 c07 c08）
- 2026-04-11：首次系统定义 Turn-Taking 的深层机制。
- 2026-09-16：注入 Voice Live 系列03 对话轮次实测 Claim——"Turn-Taking≠端点检测"获首个生产数据续证（VAD 判停窗 ~0.86s 是每轮延迟最大单项且属决策参数），页面脱离全 stale 状态。
- 2026-10-02：注入 Voice Live 系列09"三种轮"Claim——生成轮次 / 历史 assistant 轮 / 语音轮三个对象分开，脚本朗读与阶段切换的历史风险。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 1 条
- 2026-11-29：/loop-revalidate（Loop⑥）——确认 1（对话轮次延迟分解，证据类型标实测经验）
- 2026-12-18：注入 GUI 域实例（Computer Use 系列十，Skydive）。

## 关联概念


- [[speech-technology-stack]] — `part-of` Turn-Taking 是 Core Processing 层的关键组件
- [[computer-use]] — `contrasts` 同一轮次状态机问题的 GUI 域版本：截图式 computer use 是半双工，流式 computer use 把轮次内化进模型
- [[voice-agent-build-approach]] — `constrains` 选项 C 的工程量主要来自轮次控制

## 来源日记

- [[Speech技术全景]] — Section 四 Turn-Taking 深度解析
- [[2026-04-06-企业级实时语音Agent]] — Turn Detection 与 Azure VAD 对比
- [[Voice-Live系列03：数字人出场延迟优化]] — 对话轮次延迟分解与多轮稳定性生产实测（第六节）
- [[Voice-Live系列09：脚本朗读的机制化]] — 3.3 节"它算不算一个 turn"三分法与"中途交给模型时历史是否完整"
- [[Voice-Live系列06：轮次控制的五道关卡]] — 2026-10-03 实测更正：WS PCM 下行上 `interrupt_response` 空转，截断只能客户端做
- [[Computer-Use与Browser-Use系列10：从轮询到流式]] — 截图式 computer use 即半双工、用户接管的客户端仲裁与 barge-in 同构

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 turn-taking `constrains` voice-agent-build-approach｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 eada1461
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 turn-taking `part-of` speech-technology-stack｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 eada1461
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜去掉关系 turn-taking `contrasts` grapheme-to-phoneme｜—｜退役关系 [[turn-taking]] `contrasts` [[grapheme-to-phoneme]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 be04079d
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜去掉关系 turn-taking `uses` voice-live-agent｜—｜退役关系 [[turn-taking]] `uses` [[voice-live-agent]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 50eda260
