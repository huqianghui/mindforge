---
title: "语音脚本朗读域实例——读题三代路径从 prompt 约束（隐式 assistant item / 显式 verbatim instructions）到机制约束（`pre_generated` 文本不进模型）；换模型后 prompt 约束漂移实证 by instruction 的脆弱；配套\"能用机制绝不用 prompt\"原则表与协议级开关"
id: architecture-constraint-over-agent-learning-c03
tags:
  - wiki
  - claim
---

### Claim: 语音脚本朗读域实例——读题三代路径从 prompt 约束（隐式 assistant item / 显式 verbatim instructions）到机制约束（`pre_generated` 文本不进模型）；换模型后 prompt 约束漂移实证 by instruction 的脆弱；配套"能用机制绝不用 prompt"原则表与协议级开关
- **ID**：architecture-constraint-over-agent-learning-c03
- **关于**：[[architecture-constraint-over-agent-learning]]
- **来源**：[[Voice-Live系列09：脚本朗读的机制化]]
- **首次出现**：2026-09-30
- **最近更新**：2026-10-02
- **最近核实**：2026-09-30
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-09-30｜支持｜[[Voice-Live系列09：脚本朗读的机制化]]｜步骤：gpt-4o 换 gpt-5-mini 后真实会话中读题被改写；改用 pre_generated 后 usage 中 input_tokens 为 0

> 本决策在 Realtime 协议层的第二个落地点（第一个是 09-25 的 judge / speaker 分离）：题库驱动场景里读题经模型复述后被改写、甚至被替换成模型自己编的一道题——根因是**读题仍是一次模型推理**（每个 `response.create` 都是一次"想"，模型看到的是整段对话历史，到中后段按惯性做了面试官该做的事），而 "verbatim" 是 prompt 约束，它在**求**模型照读，gpt-4o 听劝、gpt-5-mini 不一定。三代路径：第一代 `conversation.item.create(role=assistant)` + 裸 `response.create` 是隐式 prompt 约束；第二代 per-turn `instructions` "say ONLY this, verbatim" 是显式 prompt 约束，可以长期稳定、换模型就漂；第三代 `response.create` 带 `pre_generated_assistant_message` 是**机制约束**——服务端对给定文本直接 TTS、跳过模型推理，"不许改写"从对模型的要求变成协议上做不到的事（by construction）。因区域原生模型限制切换模型时读法若不重验，这个现象会直接出现在真实会话里——这是"by instruction 随模型而变"的直接证据。配套原则表（要保证的事 → 用什么保证 → 为什么不用 prompt）：题目原文一字不差→`pre_generated`（prompt verbatim 实测会漂）；不插话→`create_response=false`（单个布尔比"请勿打断"可靠）；不追问不纠偏→judge verdict 集合只有 `(wait, nudge)`，`follow_up` / `redirect` 直接不认（模型再想追问也发不出来）；nudge 不变相提问→服务端疑问句守卫（prompt 里"不要问问题"是软约束）；不泄露评分→judge prompt 不放 rubric 再加泄露守卫（模型看不见的东西无从泄露）；什么时候说→后端状态机 + 页面时序（时序不该交给模型判断）；**说什么字**（用词、耐心、是否致谢）→prompt，这才是它擅长的且只影响模型生成的文本；**怎么发声**→`session.voice` 会话参数，prompt 碰不到语音层。决策清单五问：内容谁定（后端定用 `pre_generated`，必须现场生成才让它"想"且优先在后端 LLM 生成成文本再 TTS）/ 时机谁定（页面或状态机用事件与计时器，不依赖 `create_response=true`）/ 有没有不该说的（写成代码守卫，prompt 只是第一道网）/ 怎么证明说对了（抓 WS 帧断言发出的文本与转写等于期望）/ 调的是字还是声。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.85（gpt-4o → gpt-5-mini 切换后真实会话中读题被改写 / 编题；`pre_generated` 实测 `input_tokens: 0`）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1d2bec3a
