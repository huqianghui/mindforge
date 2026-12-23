---
title: "当前 demo 用阈值过滤 reward>0，不是固定切 50%"
id: sft-rejection-sampling-hands-on-c03
tags:
  - wiki
  - claim
---

### Claim: 当前 demo 用阈值过滤 reward>0，不是固定切 50%
- **ID**：sft-rejection-sampling-hands-on-c03
- **关于**：[[sft-rejection-sampling-hands-on]]、[[rejection-sampling-finetuning]]
- **关于关系**：[[sft-rejection-sampling-hands-on]] `implements` [[rejection-sampling-finetuning]]
- **来源**：[[Agent-Lightning系列06：SFT实战]]、[[sft-rejection-sampling-hands-on]]
- **首次出现**：2026-06-26
- **最近更新**：2026-06-29
- **最近核实**：2026-07-18
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-26｜支持｜[[Agent-Lightning系列06：SFT实战]]
  - 官方文档｜2026-06-26｜支持｜[github.com/microsoft/agent-lightning（v1.0](https://github.com/microsoft/agent-lightning（v1.0)｜官方仓库示例代码
  - 推断｜2026-07-18｜支持｜[[sft-rejection-sampling-hands-on]]
  - 官方文档｜2026-07-18｜支持｜[github.com/microsoft/agent-lightning（v1.0](https://github.com/microsoft/agent-lightning（v1.0)｜官方仓库示例代码
- **复核**：2026-11-07 待定——依据：描述的是当时 demo 的实现细节，需对照 agent-lightning 当前源码核查，本轮未查

> 实跑日志 `Keeping 80 with reward greater than 0.0` 推翻了读源码时「固定切 50%」的推断——当前版本已做阈值过滤，0 分样本不会被凑满比例带进训练集，系列05 担心的污染坑在 demo 里不存在。这是「边搭边写活文档」的价值：实跑直接纠正读码推断。

> 2026-12-23 合并重复 Claim：rejection-sampling-finetuning-c03 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75；状态 stale→active｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 47d15514
- 2026-12-23 12:01｜Claude Code（合并重复）｜关于 sft-rejection-sampling-hands-on→sft-rejection-sampling-hands-on、r…；来源 Agent-Lightning系列06：SFT实战→Agent-Lightning系列06：SFT实战、sft-rej…；新增证据 推断/支持、官方文档/支持；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 792d53b5
- 2026-12-23 12:02｜Claude Code（合并重复）｜去掉关系 支持 rejection-sampling-finetuning-c03｜不变｜合并后指向被并入条目的关系已无意义，去掉｜校验 6a4d58b3
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 （无）→sft-rejection-sampling-hands-on `implem…｜不变｜补「关于关系」：这条 Claim 说明了 sft-rejection-sampling-hands-on implements rejection-sampling-finetuning｜校验 36a9ccc7
