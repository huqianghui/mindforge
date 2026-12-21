---
title: "reward 设计不是写规格是做实验——第一天就需要三份输入，只用业务直觉拍权重是可在设计当时发现的缺陷"
id: reward-design-three-inputs-c01
tags:
  - wiki
  - claim
---

### Claim: reward 设计不是写规格是做实验——第一天就需要三份输入，只用业务直觉拍权重是可在设计当时发现的缺陷
- **ID**：reward-design-three-inputs-c01
- **关于**：[[reward-design-three-inputs]]
- **来源**：[[SkillOpt系列04：APO与SkillOpt联合展望]]
- **首次出现**：2026-07-15
- **最近更新**：2026-07-15
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 reward/judge（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> video2frames 原始 reward（0.2·scene + 0.2·courier + 0.6·judge）只用了业务属性一份输入。courier 正例 0.2%（5,847 条里 13 个）**扫一遍标签就能发现**（零训练成本），发现即可推出"0.2 权重 + 对称匹配 = 常数分量"；scene 饱和在 0.94 要跑了才知道，但一次 100 条校准跑只要几美元——与 149 万 token 无效训练相比可忽略。后果是信噪比双向恶化：0.4 死权重把可观测 δ 结构性打六折（信号压缩），σ_d 里剩下的几乎全是合并 judge 噪声（噪声占比升高）——"停"字一半是任务天花板，另一半是 reward 结构自己造成的。
