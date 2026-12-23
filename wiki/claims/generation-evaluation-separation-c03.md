---
title: "写作去AI味的 Humanizer multi-pass 是分离原则在文本生成域的实例"
id: generation-evaluation-separation-c03
tags:
  - wiki
  - claim
---

### Claim: 写作去AI味的 Humanizer multi-pass 是分离原则在文本生成域的实例
- **ID**：generation-evaluation-separation-c03
- **关于**：[[generation-evaluation-separation]]、[[ai-writing-fingerprint]]
- **关于关系**：[[ai-writing-fingerprint]] `uses` [[generation-evaluation-separation]]
- **来源**：[[去除AI味]]
- **首次出现**：2026-06-29
- **最近更新**：2026-07-18
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-29｜支持｜[[去除AI味]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> 去除"AI味"的 Agent 架构采用 Writer→Humanizer→Reviewer 三者分离：Writer 生成初稿、Humanizer 识别并改写 AI 痕迹、Reviewer 做最终人味检测。文章明确指出三者必须分离的理由是"避免自己改自己的盲区"——这与 maker/checker 不能既当运动员又当裁判是同一原则，证明生成-评估分离不止适用于 Coding Agent，在文本生成/去同质化场景同样成立。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7（2026-07-18 由 0.6 上调——来源含消融实验验证，按经验证来源规则设为 max(当前, 0.7)）→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 aa59208a
