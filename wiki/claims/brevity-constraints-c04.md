---
title: "RADAR（IRT-based Router）为 Problem-Aware Routing 提供可落地方案"
id: brevity-constraints-c04
tags:
  - wiki
  - claim
---

### Claim: RADAR（IRT-based Router）为 Problem-Aware Routing 提供可落地方案
- **ID**：brevity-constraints-c04
- **关于**：[[brevity-constraints]]
- **来源**：[[2026-04-29-简洁约束逆转模型性能层级]]
- **首次出现**：2026-04-30
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 第三方文章｜2026-11-07｜支持｜[people.umass.edu/~andrewlan/papers/26iclr-radar.pd](https://people.umass.edu/~andrewlan/papers/26iclr-radar.pdf)
  - 实验论文｜2026-11-07｜支持｜[arxiv.org/html/2509.25426v1（Poster](https://arxiv.org/html/2509.25426v1（Poster)｜论文原文；阅读笔记见来源
  - 推断｜2026-04-30｜支持｜[[2026-04-29-简洁约束逆转模型性能层级]]
- **复核**：2026-11-07 确认——依据：RADAR: Reasoning-Ability and Difficulty-Aware Routing 论文 Published as a conference paper at ICLR 2026，使用 IRT 估计查询难度与模型配置能力；路由延迟约 6.89ms：https://people.umass.edu/~andrewlan/papers/26iclr-radar.pdf 与 https://arxiv.org/html/2509.25426v1（Poster 形式未核对）

> ICLR 2026 Poster。借鉴心理测量学 Item Response Theory（IRT），给查询打"难度分"、给模型打"能力分"，实现查询级路由。难度高→大模型+深度推理，难度低→小模型+简洁快速。但距离工程落地仍有距离。

## 修改记录

- 2026-12-23 13:06｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 第三方文章/支持、实验论文/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 7409755f
