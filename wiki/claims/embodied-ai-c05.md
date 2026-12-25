---
title: "入场点由能力级别决定而非模型新旧——Level 0 传统方案 → L1 模仿学习（ACT，几十条 demo）→ L2 VLA → L3 世界模型，升级触发条件是任务泛化需求与数据量"
id: embodied-ai-c05
tags:
  - wiki
  - claim
---

### Claim: 入场点由能力级别决定而非模型新旧——Level 0 传统方案 → L1 模仿学习（ACT，几十条 demo）→ L2 VLA → L3 世界模型，升级触发条件是任务泛化需求与数据量
- **ID**：embodied-ai-c05
- **关于**：[[embodied-ai]]、[[vision-language-action-model]]、[[world-model]]
- **关于关系**：[[vision-language-action-model]] `part-of` [[embodied-ai]]；[[world-model]] `part-of` [[embodied-ai]]；[[vision-language-action-model]] `contrasts` [[world-model]]
- **来源**：[[落地实践系列03：分层选型决策]]
- **首次出现**：2026-09-20
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-20｜支持｜[[落地实践系列03：分层选型决策]]

> 具身智能是分层栈不是单一模型：World Model（Cosmos 3）、VLA（GR00T/π0/OpenVLA）、Robot Learning（LeRobot——"最容易被低估的一环"，LeRobotDataset 标准化 episode 格式=数据资产化，VLA 最核心资产是 robot trajectory data 而非模型）、3D/Spatial、Simulation（Isaac）各答各的问题，选型按层进行。任何"给机器人加 X 能力"的需求都可套用"定层 → 拆线 → 接栈"三步决策模板。注意：单篇咨询讨论成文、无自身 POC 实践验证。

## 修改记录

- 2026-12-23 12:05｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 91bf00c1
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→vision-language-action-model `part-of` …｜不变｜边 Claim 归位：论断说明 [[vision-language-action-model]] `part-of` [[embodied-ai]]；[[world-model]] `part-of` [[embodied-ai]]（2026-12-25 用户确认按预判写回）｜校验 b3fd435a
- 2026-12-25 14:23｜/edge-claims｜关于关系 vision-language-action-model `part-of` …→vision-language-action-model `part-of` …｜不变｜边 Claim 归位：VLA 是 L2、世界模型是 L3（2026-12-25 第三轮，用户确认准则）｜校验 c1514d64
