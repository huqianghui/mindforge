---
title: "Memory 加载进上下文也不等于会被遵守——系统给 CLAUDE.md 的 framing 是\"必须照做、覆盖默认行为\"，给 Memory 的是\"可能相关也可能不相关\"；行为规则放 Memory 会输给模型的默认策略，所以行为规则要提权到 CLAUDE.md，Memory 只放背景知识"
id: claude-code-memory-system-c07
tags:
  - wiki
  - claim
---

### Claim: Memory 加载进上下文也不等于会被遵守——系统给 CLAUDE.md 的 framing 是"必须照做、覆盖默认行为"，给 Memory 的是"可能相关也可能不相关"；行为规则放 Memory 会输给模型的默认策略，所以行为规则要提权到 CLAUDE.md，Memory 只放背景知识
- **ID**：claude-code-memory-system-c07
- **关于**：[[claude-code-memory-system]]
- **来源**：[[Claude-Code系列05：六层记忆体系]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-16
- **最近核实**：2026-04-13
- **等级**：已验证
- **置信度**：0.9
- **状态**：stale
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-04-13｜支持｜[[Claude-Code系列05：六层记忆体系]]｜步骤：同一条行为规则写在 Memory 里仍被多次违反，提到 CLAUDE.md 后才稳定遵守

> 亲历案例：Memory 里写着"认证网页用 Playwright、不要先试 WebFetch"，模型仍按默认策略先试 tavily、再试 WebFetch、最后才用 Playwright，浪费两次。根因不在加载机制而在 framing：模型按"MUST follow"与"may or may not be relevant"自动设定优先级，Memory 规则与默认行为冲突时默认行为胜出。由此得出两类信息的放法——行为规则（遇到 X 必须做 Y）需要强约束，放 CLAUDE.md / rules，绝对禁止类再评估 hook；背景知识（用户画像、项目上下文、资源指针）只需被了解，留在 Memory。提权触发：反馈含"必须 / 不要 / 禁止"、Memory 规则被违反过一次、用户说"绝对不要"。本库的记忆提权协议即源于此。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.75→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 52a0ce71
