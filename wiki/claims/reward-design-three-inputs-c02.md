---
title: "两本账分家——验收分逐字节不动，优化 reward 单独按信噪比设计"
id: reward-design-three-inputs-c02
tags:
  - wiki
  - claim
---

### Claim: 两本账分家——验收分逐字节不动，优化 reward 单独按信噪比设计
- **ID**：reward-design-three-inputs-c02
- **关于**：[[reward-design-three-inputs]]
- **来源**：[[SkillOpt系列04：APO与SkillOpt联合展望]]
- **首次出现**：2026-07-15
- **最近更新**：2026-07-15
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 reward/judge（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 用一个"按业务直觉加权"的函数同时充当验收分和训练信号是根本缺陷。分家后：验收分不动（历史可比、汇报口径、最终 faceoff 裁决）；优化 reward 只喂训练循环，四个结构决策逐一对症实测病灶——拆分 judge（0.45/0.20/0.10，噪声 1/√3 收缩）、饱和分量约束化（scene 错 ×0.5、courier 误报 ×0.3）、canary 套件、rule_compliance 0.25（正则/词数确定性打分，prompt 要求它们但 reward 从未测量它们）。预期分子放大 + 分母减半（σ_d 0.12→0.06），让 APO 排序和 SkillOpt 门控同时重新可分辨。沟通层同样分家：汇报永远用验收分和 hard 比率（"可直接交付比例从 59% 到 X%"），soft_opt 是工程内部量纲不出场。
