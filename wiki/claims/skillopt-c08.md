---
title: "SkillOpt × Dream-RSI 同构分工——procedural knowledge vs search behavior，真实 rollout vs 离线 replay"
id: skillopt-c08
tags:
  - wiki
  - claim
---

### Claim: SkillOpt × Dream-RSI 同构分工——procedural knowledge vs search behavior，真实 rollout vs 离线 replay
- **ID**：skillopt-c08
- **关于**：[[skillopt]]、[[recursive-self-improvement]]
- **关于关系**：[[recursive-self-improvement]] `uses` [[skillopt]]
- **来源**：[[2026-09-22-Dream-RSI]]
- **首次出现**：2026-09-22
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-22｜支持｜[[2026-09-22-Dream-RSI]]

> 骨架同构：记 bad case→探索→修改→打分→保留；对象不同：SkillOpt 改 skill.md 文本（procedural knowledge），Dream-RSI 改 policy.py 调度代码（search behavior）；验证方式不同：held-out 真实 rollout vs 历史树离线 replay——对应 RL 的 exploitation vs exploration，两者可同时挂载互不冲突。"自我改进的瓶颈是改了之后敢不敢信"：validation gate 与 replay simulator 是同一命题的两种解法。启发：SkillOpt 历史 trajectory 里躺着"当时若用别的 skill 会怎样"的部分信息，哪些验证环节可借 replay 降成本值得探索。开放问题（两篇论文都未答）：双层优化的干涉——skill 变了之后，旧 discovery tree 的 replay 是否失效。（论文初读，置信度留低）

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 86f77423
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→recursive-self-improvement `uses` skill…｜不变｜边 Claim 归位：论断说明 [[recursive-self-improvement]] `uses` [[skillopt]]（2026-12-25 用户确认按预判写回）｜校验 ee09ffb3
