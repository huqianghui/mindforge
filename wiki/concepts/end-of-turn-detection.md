---
title: "End-of-Turn Detection（话轮结束检测 / EOU）"
created: "2026-09-25"
updated: "2026-10-08"
tags:
  - wiki
  - concept
  - voice
  - turn-taking
aliases:
  - "EOU"
  - "end of utterance detection"
  - "话轮结束检测"
related:
  - "[[voice-activity-detection]]"
  - "[[turn-taking]]"
  - "[[speech-technology-stack]]"
  - "[[voice-live-agent]]"
  - "[[llm-as-a-judge]]"
---

# End-of-Turn Detection（话轮结束检测 / EOU）

## 摘要

End-of-Turn / End-of-Utterance（EOU）检测回答"**这句话说完了没**"——它是语音 Agent 栈里介于 VAD（声学层"声音停了没"）与 turn-taking（轮次协调层"该不该接话"）之间的独立一层。VAD 只能在"手快"和"迟钝"之间选（想词的停顿和说完无法区分），EOU 引入语言/声学完整性判断：VAD 发现静音后不立刻判停，先让 EOU 模型对累计转写打"这句话完整了"的概率，过阈值立刻判停、没过最多再等 `timeout_ms`——**延迟只加在"看起来没说完"的停顿上**。

三代方法谱系：① 静音阈值（`silence_duration_ms`，所有基础 VAD）→ ② 文本语义（Azure `end_of_utterance_detection` semantic_detection_v1(_multilingual)；LiveKit 2024 文本 turn-detector，已弃用）→ ③ 音频原生（语义+语调/音高/节奏：Voice Live 2026-06-01-preview `smart_end_of_turn_detection`、LiveKit Turn Detector v1.0、Pipecat Smart Turn）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[end-of-turn-detection-c01]] 文本语义 EOU 有天花板但没有退役——音频原生是新增不是替换（待验证 · active）
- [[end-of-turn-detection-c02]] azure_semantic_vad ≠ EOU——同名"semantic VAD"两家语义不同，起止检测与完整性判断是两个可选项（待验证 · stale）
- [[end-of-turn-detection-c03]] EOU 只决定"何时触发判停"，不决定"是否放行开轮"——挡得住句中想词，挡不住完整句后想下一要点，也挡不住客户端补发（待验证 · active）
- [[end-of-turn-detection-c04]] 配置与验证细节——嵌在 turn_detection 内、字段名随版本变过、生效核验看 session.updated 回显与误判完成率（可用 · stale）
- [[end-of-turn-detection-c05]] Azure EoU 有两种实现、可达性不同——文本型（`semantic_detection_v1_multilingual`）工作在识别文本上、需要 Voice Live 自己的识别器、只在级联可用；音频型（`smart_end_of_turn_detection`）工作在输入音频流上、所有管线可用，是严格超集；分段行为实测等价，`timeout_ms` 调到 1000 判定延迟即持平（已验证 · stale）

**也关于本页的 Claim**（主页面在别处）

- [[cascaded-vs-e2e-voice-c07]] 语音 agent 的瓶颈已经从"听清"转到"该不该动"——要在感知和推理之外单设一层决策，决定执行、等待、追问还是不出声（待验证 · active）
- [[llm-as-a-judge-c06]] judge 的时延与知识边界决定其在实时链路中的位置——EOU 洗触发、judge 做决策；视频域新实例：物理合理性判官（待验证 · active）
- [[voice-activity-detection-c05]] OpenAI semantic_vad 只做 end-of-turn 检测，不等于打断能力（范围限定：指 OpenAI 模型内置 semantic_vad）（可用 · stale）
- [[voice-activity-detection-c08]] 同名"semantic VAD"两家语义不同——Azure azure_semantic_vad 管起止检测的噪音鲁棒性，EOU 另配；打断是编排层策略开关，与判停/开轮正交（可用 · stale）

**说明本页关联的 Claim**

- 本页 `contrasts` [[llm-as-a-judge]]：[[llm-as-a-judge-c06]]
- 本页 `extends` [[voice-activity-detection]]：[[end-of-turn-detection-c02]]
- [[llm-as-a-judge]] `contrasts` 本页：[[llm-as-a-judge-c06]]
- [[voice-activity-detection]] `produces` 本页：[[end-of-turn-detection-c02]]、[[voice-activity-detection-c05]]、[[voice-activity-detection-c08]]
<!-- CLAIMS:END -->

## 冲突与演进

- 本页建立前，[[turn-taking]]"Turn-Taking≠端点检测"与 [[voice-activity-detection]]"Semantic VAD 只做 end-of-turn 检测"两条 Claim 已把 EOU 当前置概念使用——后者的对象是 OpenAI `semantic_vad`，与 Azure `azure_semantic_vad` 的范围区分见本页第二条 Claim（该页已同步做范围限定）。
- 2026-10-08：注入 Voice Live 系列15 第三节「EoU 两种实现决定可达性」Claim——此前「realtime 用不了」的判断错在 EoU 实现选择，不在模型；首条 Claim 获 Azure 侧具体形态续证。

## 关联概念

- [[voice-activity-detection]] — `extends` VAD 判"声音停了"，EOU 在其上判"话说完了"
- [[turn-taking]] — `part-of` 轮次协调的判停环节：EOU 洗干净判停信号，开轮/生成是另外两个独立决策点
- [[llm-as-a-judge]] — `contrasts` EOU 小模型（几十 ms、不知任务）与 LLM judge（几百 ms、知道任务）叠放不替代

## 来源日记

- [[2026-09-23-周三]] — Voice Live 轮次控制讨论成文（VL06，09-24 拆出 VL08 应答门控篇）
- [[Voice-Live系列15：realtime模型与数字人]] — 第三节：EoU 文本型 / 音频型两种实现、五组合可达性矩阵与分段等价实测

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 end-of-turn-detection `extends` voice-activity-detection；批准关系 end-of-turn-detection `part-of` turn-taking｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 5c6b659b
