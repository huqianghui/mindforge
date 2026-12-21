---
title: "Spatial Memory 的数据库式消费与\"编译一次、持续查询\"同构——知识编译原则的空间域实例"
id: personal-knowledge-compiler-c10
tags:
  - wiki
  - claim
---

### Claim: Spatial Memory 的数据库式消费与"编译一次、持续查询"同构——知识编译原则的空间域实例
- **ID**：personal-knowledge-compiler-c10
- **关于**：[[personal-knowledge-compiler]]
- **来源**：[[空间智能系列02：显式与隐式空间表达]]
- **首次出现**：2026-09-20
- **最近更新**：2026-09-25
- **置信度**：0.65
- **状态**：active

> Spatial Memory（3D+语义+时间的可查询数据库）的消费方式：Agent 发空间查询 `objects where class=camera` 直接出答案，而不是让 VLM 把 500 张历史图像重看一遍——与 PKC"知识编译一次保持最新、不在每次查询时重新推导"是同一原则：把昂贵的一次性构建（重建/提取）与廉价的高频查询分离。跨域旁证：编译式知识管理的适用条件是查询频率 ≫ 更新频率，空间域（机器人持续查地图）与知识域（wiki 持续被检索）都满足。
