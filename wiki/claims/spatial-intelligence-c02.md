---
title: "从几何到记忆隔着两层——3DGS 不是 Spatial Memory；Spatial Memory 不是一张地图而是一个数据库"
id: spatial-intelligence-c02
tags:
  - wiki
  - claim
---

### Claim: 从几何到记忆隔着两层——3DGS 不是 Spatial Memory；Spatial Memory 不是一张地图而是一个数据库
- **ID**：spatial-intelligence-c02
- **关于**：[[spatial-intelligence]]
- **来源**：[[空间智能系列02：显式与隐式空间表达]]
- **首次出现**：2026-09-20
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-20｜支持｜[[空间智能系列02：显式与隐式空间表达]]

> 五层抽象链：Perception → Geometry → 3D Semantic Map → Spatial Memory → World Model。VGGT 管"看懂"（一次前馈替代 COLMAP 优化管线，从图像恢复 pose/depth/point map），3DGS 管"存下并重现"（显式 Gaussian 集合+实时渲染），两者可组官方管线（VGGT 做 geometry init）但都只处理"现在"。几何之上先加语义（3D Semantic Map/Scene Graph：对象+位姿+关系），再加时间与生命周期（Spatial Memory：可查询、可更新的 3D+语义+时间数据库，支持 `objects where class=camera` 式空间查询），World Model 消费的 spatial state 才从这里产出。

## 修改记录

- 2026-12-23 12:05｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ef0fe642
