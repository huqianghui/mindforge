---
title: "SkillOpt 把 SGD 四大机件搬进文本空间——有界 LR / 拒绝记忆 / 慢权重 / meta-learning"
id: skillopt-c01
tags:
  - wiki
  - claim
---

### Claim: SkillOpt 把 SGD 四大机件搬进文本空间——有界 LR / 拒绝记忆 / 慢权重 / meta-learning
- **ID**：skillopt-c01
- **关于**：[[skillopt]]
- **来源**：[[2026-07-01-SkillOpt]]
- **首次出现**：2026-07-01
- **最近更新**：2026-07-01
- **置信度**：0.9
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：SkillOpt SGD 文本空间

> 四大机件逐一对标深度学习优化器：① **textual learning rate `L_t`**＝每步最多几条编辑（离散代理步长，不是 token 数/edit distance/语义距离），默认 4、cosine 衰减到 2；消融显示"有界 vs 无界"才是分水岭（有界预算 85~87，无界改写掉到 84.6），"要有界且界得适中"而非"越紧越好"。② **rejected-edit buffer**＝负样本记忆/动量，候选没过门则把被拒编辑追加进 buffer 供同 epoch 后续反射避坑，**epoch 末清空**（短命）。③ **slow-update field**＝慢权重/双时间尺度，epoch 末做纵向 diff 写进 skill 文档里 markup 围栏的受保护区，step 级快编辑改不动它，随成品出厂。④ **meta skill `m_meta`**＝learning-to-optimize，summarize"编辑模式本身"（哪类改法有效），prepend 到未来 optimizer prompt，**不出厂**。`m_meta` 改的是 optimizer 的 context 不是权重——optimizer 本身也冻结。
