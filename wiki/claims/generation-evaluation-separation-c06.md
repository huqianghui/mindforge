---
title: "Orca 人机异步分工——编写权给 Agent、手机保留指挥+审阅+提交，是评估环节的移动化实例"
id: generation-evaluation-separation-c06
tags:
  - wiki
  - claim
---

### Claim: Orca 人机异步分工——编写权给 Agent、手机保留指挥+审阅+提交，是评估环节的移动化实例
- **ID**：generation-evaluation-separation-c06
- **关于**：[[generation-evaluation-separation]]
- **来源**：[[Orca使用笔记01：多Agent编排与远程互动]]
- **首次出现**：2026-07-25
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[Mobile companion — Orca Docs](https://orca.dev/docs/mobile)｜厂商官方
  - 官方文档｜2026-11-24｜支持｜[stablyai/orca](https://github.com/stablyai/orca)｜官方仓库
  - 推断｜2026-07-25｜支持｜[[Orca使用笔记01：多Agent编排与远程互动]]
- **复核**：2026-11-24 确认——依据：[Mobile companion — Orca Docs](https://orca.dev/docs/mobile)（仍定位为"桌面的遥控器、刻意不做完整编辑器"，配对的桌面持有 agent 会话；手机上可看变更文件、stage、commit，新增在 diff 里读写 PR review 评论、解决冲突完成合并）；[stablyai/orca](https://github.com/stablyai/orca) README（Review AI Output：在 diff 行上批注并回传 agent）。评估侧能力比原记录更完整，置信度 +0.1

> Orca 的产品分工把分离原则做成了物理形态：生成侧（写代码）完全交给 desktop/server 上的 Agent 编队，人类在手机上只保留评估侧动作——下指令（指挥）、看 diff（审阅）、批准 commit（拍板）。评估环节因此可以移动化、碎片化（地铁上审 diff），而生成环节保持重算力常驻。这说明生成-评估分离不仅是 Agent 内部架构原则，还能落成人机之间的异步协作边界：人类正在整体向评估侧迁移。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 77ca5960
