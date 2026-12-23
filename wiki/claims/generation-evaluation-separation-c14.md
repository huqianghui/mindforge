---
title: "语音轮次域续证——judged 模式把 LLM 放在后端出结构化 verdict（允许集合由代码给、有序检查再结论、不给 rubric），speaker 是 `pre_generated` TTS，否决权在校验代码；\"受约束生成档模型说什么就播什么\"的短板因此消失"
id: generation-evaluation-separation-c14
tags:
  - wiki
  - claim
---

### Claim: 语音轮次域续证——judged 模式把 LLM 放在后端出结构化 verdict（允许集合由代码给、有序检查再结论、不给 rubric），speaker 是 `pre_generated` TTS，否决权在校验代码；"受约束生成档模型说什么就播什么"的短板因此消失
- **ID**：generation-evaluation-separation-c14
- **关于**：[[generation-evaluation-separation]]
- **来源**：[[Voice-Live系列09：脚本朗读的机制化]]
- **首次出现**：2026-09-30
- **最近更新**：2026-10-02
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-30｜支持｜[[Voice-Live系列09：脚本朗读的机制化]]

> 本页 09-25"judge 与 speaker 分离的第四域实例"的落地形态：judged 模式里 LLM 在**后端**（文本模型 chat 调用、reasoning 关闭）拿候选人的草稿转写只回答一个问题"这句话是不是说完了"，产出的 nudge 文本再作普通文本走 `pre_generated` TTS 播出——**Voice Live 里的模型仍然一句不生成**。LLM 的自由度被限制在一个可以单元测试、可以 eval、可以加守卫的 JSON 输出里，而不是直接对着候选人开口；系列08 内容三档里 nudge 走"受约束生成"档，但生成发生在后端、经代码校验、再以 `pre_generated` 播出，于是那一档原本"模型说什么就播什么、没有否决权"的短板消失——否决权在校验代码手里。judge prompt 与代码的配合写法：**有序检查再给结论**（reasoning 关闭的小模型直接问"要不要说话"会把停顿当"还在说"，让它先引用"最后几个词"再判"是否说完"最后才给 verdict，顺序本身就是约束）；**允许的 verdict 由代码给**（prompt 写 "Allowed verdicts right now: wait, nudge."，parse 时不在集合内一律 `wait` 并发 error 事件，prompt 与代码引用同一份集合）；**不给它不需要的信息**（nudge 不需要 rubric 就不放——模型看不见的东西无从泄露，少一段上下文等于少一种泄露少一份 token）；**输出形状再过一遍代码**（长度上限、泄露守卫、疑问句守卫，任一不过就静音，"宁可不说，不可说错"）；**persona prompt 在前、契约在后并声明覆盖**（管理员可改语气改不动规则）。配套原则表"能用机制绝不用 prompt，prompt 只管模型生成的字"归 [[architecture-constraint-over-agent-learning]]。

> 2026-10-08 补充（Voice Live 系列14 第九节）："为什么不把 judge 的模型直接接到 `create_response`"给出三道独立的墙——题从哪来变了（题库逐字 vs 模型自编）、`create_response` 是单布尔表达不出"只判决、绝不即兴"的窄合同、结构化契约 / 引用检查 / 泄漏守卫 / 超时转 `wait` 一条自由语音 turn 全给不了。即 judge "用模型"与 `create_response` "用模型"不是同一个杠杆，判断与开口是刻意分开而非"能复用却没复用"。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 fef11ffc
