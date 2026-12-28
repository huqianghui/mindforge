---
title: "\"桌面上的流式感知加动作\"在 Skydive 之前分散在三个互不往来的社区——流式视频理解做\"边看边说\"、GUI agent 做\"看懂界面\"、机器人 VLA 做\"边做边想\"；GUI agent 停在回合制，主因是基准是回合制的"
id: computer-use-c25
tags:
  - wiki
  - claim
---

### Claim: "桌面上的流式感知加动作"在 Skydive 之前分散在三个互不往来的社区——流式视频理解做"边看边说"、GUI agent 做"看懂界面"、机器人 VLA 做"边做边想"；GUI agent 停在回合制，主因是基准是回合制的
- **ID**：computer-use-c25
- **关于**：[[computer-use]]、[[vision-language-action-model]]
- **关于关系**：[[vision-language-action-model]] `contrasts` [[computer-use]]
- **来源**：[[Computer-Use与Browser-Use系列10：从轮询到流式]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-16｜支持｜[[Computer-Use与Browser-Use系列10：从轮询到流式]]

> GUI agent 的主流基准（OSWorld 一类）都是"给状态、出动作"，论文自然也是回合制；ShowUI 名字里有 interleaved streaming，指的是训练序列里截图与动作交错，推理仍是一帧一动作。作者列的另外三个原因：难点在系统而非算法（连续视频的 KV cache、整桌面 token 预算、低延迟传输、客户端注入，发不了论文也付不起算力）；没有同时满足桌面分辨率、连续视频输入、动作输出与推理能力的开源模型；发布太新。社区划分与归因是作者的综述判断，各论文只按其摘要与文章转述；机器人侧的实时推理解法见 [[action-chunking]]。流式感知—动作循环本身暂不单独建页（HOLD，单篇定义）。

## 修改记录

- 2026-12-23 11:48｜迁移（第 4 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.4→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e548bb3b
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 computer-use `contrasts` vision-languag…→vision-language-action-model `contrasts…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 fd6ac09f
