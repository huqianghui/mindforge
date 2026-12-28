---
title: "AI Writing Fingerprint（AI 味）"
created: "2026-11-24"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - writing
  - communication
  - llm
aliases:
  - "AI 味"
  - "AI味"
  - "去 AI 味"
  - "Humanizer"
related:
  - "[[generation-evaluation-separation]]"
  - "[[presentation]]"
  - "[[communication]]"
---

# AI Writing Fingerprint（AI 味）

## 摘要

"AI 味"是读者对 LLM 生成文本的直觉识别：读起来太顺、太正确、像模板。它不是玄学，而是一组可以辨识和描述的语言指纹，分内容、语言、风格、交流四类。来源也说得清：模型偏好统计上最可能的表达、RLHF 把语态收敛成"完美学生"、产品的系统提示把输出锚定在结构化格式上、保守的采样参数挑走了低概率但精彩的表达。去除可以在提示、后处理、agent、模型四层做，其中 agent 层的 Writer → Humanizer → Reviewer 是 [[generation-evaluation-separation]] 在文本生成域的实例。与"AI 味"相对的是"人味"：意料之外的妥帖比喻、不合语法却恰到好处的表达、带着个人记忆的细节。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[ai-writing-fingerprint-c01]] AI 味是一组可辨识的语言指纹，分内容、语言、风格、交流四类；中文有自己的一套信号，检测器对中文的准确率也更低（待验证 · active）
- [[ai-writing-fingerprint-c02]] AI 味有四个来源——条件概率偏好最常见的表达、RLHF 把语态收敛成"完美学生"、系统提示把输出锚定在结构化格式、保守采样挑走了低概率但精彩的表达（待验证 · active）
- [[ai-writing-fingerprint-c03]] 去 AI 味分四层做——提示层注入人格与禁用词、后处理按"检测 → 改写 → 审计"三遍扫、agent 层把写作与去痕和评审分开、模型层改训练数据与采样；最有效的做法仍是让 AI 搭脚手架、核心表达自己写（待验证 · active）
- [[ai-writing-fingerprint-c04]] 检测与反检测会一直对抗下去，判断标准会从"文本像不像人写的"转向"写作过程像不像人做的"；最终的区分不在文本，而在真诚与责任归属（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[generation-evaluation-separation-c03]] 写作去AI味的 Humanizer multi-pass 是分离原则在文本生成域的实例（待验证 · active）

**说明本页关联的 Claim**

- 本页 `uses` [[generation-evaluation-separation]]：[[generation-evaluation-separation-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/extract-knowledge 厚度补抽建页。全库深入讨论这个主题的只有一篇文章，不满足原子概念页"2 篇以上引用"的门槛；但它在文中被定义并系统展开（四类指纹、四个成因、四层去除），wiki 里又没有能自然挂靠的写作类页面，按"书、论文、文章同一标准"建页，归入"沟通与表达"分类。之前只有 agent 层那一点作为 [[generation-evaluation-separation]] 的 Claim 收入。

## 关联概念

- [[communication]] — `part-of` 沟通与表达里"写"的一侧
- [[generation-evaluation-separation]] — `uses` agent 层的 Writer → Humanizer → Reviewer 是生成与评估分离在文本域的实例

## 来源日记

- [[去除AI味]] — AI 味的四类模式、中英差异、四个成因、四层去除方法、检测军备竞赛与"人味"的追问

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 ai-writing-fingerprint `part-of` communication｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 457e8842
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 ai-writing-fingerprint `contrasts` presentation｜—｜改为候选 [[ai-writing-fingerprint]] `contrasts` [[presentation]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 a3ca24d1
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 ai-writing-fingerprint `contrasts` presentation｜—｜退役 [[ai-writing-fingerprint]] `contrasts` [[presentation]]：不是二选一，用户判断层面不同：同属沟通与表达的兄弟话题，已各自 part-of communication；原两侧各写一次（2026-12-28 /evolve-wiki 逐条确认）｜校验 1e6b4e21
