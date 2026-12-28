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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-04-13｜支持｜[[Claude-Code系列05：六层记忆体系]]｜步骤：同一条行为规则写在 Memory 里仍被多次违反，提到 CLAUDE.md 后才稳定遵守
  - 官方文档｜2026-12-28｜限定｜[How Claude remembers your project](https://code.claude.com/docs/en/memory.md)｜CLAUDE.md 是上下文而非强制配置；强制靠 managed settings / hook
- **复核**：2026-12-28 修订——依据：[How Claude remembers your project](https://code.claude.com/docs/en/memory.md)

> 亲历案例：Memory 里写着"认证网页用 Playwright、不要先试 WebFetch"，模型仍按默认策略先试 tavily、再试 WebFetch、最后才用 Playwright，浪费两次。根因不在加载机制而在 framing：CLAUDE.md 的包装文字是"MUST follow"类强措辞，Memory 没有这层强调（早期版本里是"may or may not be relevant"，措辞随版本变化），模型按此自动设定优先级，Memory 规则与默认行为冲突时默认行为胜出。官方文档也只把 CLAUDE.md 定位为上下文而非强制配置，绝对禁止类要靠 hook 或权限设置。由此得出两类信息的放法——行为规则（遇到 X 必须做 Y）需要强约束，放 CLAUDE.md / rules，绝对禁止类再评估 hook；背景知识（用户画像、项目上下文、资源指针）只需被了解，留在 Memory。提权触发：反馈含"必须 / 不要 / 禁止"、Memory 规则被违反过一次、用户说"绝对不要"。本库的记忆提权协议即源于此。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.75→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 52a0ce71
- 2026-12-28 16:57｜/revalidate｜最近更新 2026-11-16→2026-12-28；复核 （无）→2026-12-28 修订——依据：[How Claude remembers…；新增证据 官方文档/限定；引文改写｜状态 stale→active｜修订：行为规则放 CLAUDE.md 比放 Memory 更稳是本人实测，官方也说 CLAUDE.md 只是上下文而非强制；但"Memory 的 framing 是 may or may not be relevant"这句措辞官方文档没写，且当前版本注入 Memory 时我这一轮的上下文里没有该措辞，是版本相关的观察，不是官方保证。｜校验 79846580
