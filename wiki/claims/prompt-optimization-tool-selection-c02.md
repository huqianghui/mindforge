---
title: "先解决 reward + 噪声 + 数据量，框架只是引擎不是方向盘"
id: prompt-optimization-tool-selection-c02
tags:
  - wiki
  - claim
---

### Claim: 先解决 reward + 噪声 + 数据量，框架只是引擎不是方向盘
- **ID**：prompt-optimization-tool-selection-c02
- **关于**：[[prompt-optimization-tool-selection]]
- **来源**：[[Prompt优化系列01：工具选型]]
- **首次出现**：2026-06-24
- **最近更新**：2026-06-24
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 APO/SkillOpt/成熟度（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 比"选哪个框架"更重要的事：真正的瓶颈是 reward 设计 + 评估噪声 + 数据量。小数据集标准误会盖过真实增益、reward 设错会让框架"忠实地优化噪声"、数据量不足无法可靠确认提升。落地顺序应是先把评测集和 reward 做扎实（降噪、对齐真实目标），再谈用哪个优化器——否则无论 DSPy 还是 agent-lightning 都只是在噪声里挑最大值。
