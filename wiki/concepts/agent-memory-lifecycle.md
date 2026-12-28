---
title: "Agent Memory Lifecycle"
created: "2026-11-04"
updated: "2026-11-18"
tags:
  - wiki
  - concept
  - agent
  - memory
  - self-improvement
  - github-copilot
aliases:
  - "Agent 记忆的生命周期"
  - "记忆的信任与遗忘"
  - "Copilot Memory 生命周期"
related:
  - "[[claude-code-memory-system]]"
  - "[[github-copilot]]"
  - "[[recursive-self-improvement]]"
  - "[[agent-runtime]]"
  - "[[resident-vs-session-agent-runtime]]"
---

# Agent Memory Lifecycle（Agent 记忆的生命周期）

## 摘要

Agent 跨会话记忆不只是"存下来、下次读"，而是一条带信任与遗忘的生命周期：**产生 → 写入过滤 → 存储 → 按相关性检索 → 使用前核对 → 投票 → 未被强化即过期**。这套机制回答两个问题：一条记忆凭什么还能被信任（锚定到可核对的证据，并在每次使用中被重新验证），以及记忆库怎么不无限膨胀（过期只能靠再次验证续期）。

目前的完整实现样本是 GitHub Copilot Memory（GA），加上 Copilot Dreaming（预览）在会话之外的离线整理。拿它对照 [[claude-code-memory-system]] 的分层与提权、以及 [[recursive-self-improvement]] 的分级与门控，可以看出 agent 记忆在可信度、遗忘、写权限、可审计性上的几种取舍。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-memory-lifecycle-c01]] 记忆的信任来自"使用前核对 + 投票"，遗忘来自过期——只有 upvote 续期，单纯被检索不续期（可用 · active）
- [[agent-memory-lifecycle-c02]] 记忆按"对谁成立"分类而不是按"谁说的"——仓库事实团队共享、个人偏好跟人走，两者的 citations 指向不同（可用 · active）
- [[agent-memory-lifecycle-c03]] 写入过滤分两层——系统强制拦截凭据与模型控制 token，其余敏感内容只靠模型自觉（可用 · active）
- [[agent-memory-lifecycle-c04]] 子 agent 只读记忆是记忆库的单写者约束——写与投票收归协调者，防局部视角污染（可用 · active）
- [[agent-memory-lifecycle-c05]] 会话中的在线强化与会话外的离线整理是两个回路——离线整理改上下文不改权重，关掉不等于回滚（可用 · active）
- [[agent-memory-lifecycle-c06]] 记忆方案的取舍在"团队共享 + 自动遗忘"与"可见 + 可回滚"之间——后端记忆不可 diff，文件记忆没有自动过期（可用 · active）
- [[agent-memory-lifecycle-c07]] 离线整理的回滚是不对称的——记忆与 review 指引直接改、只有 instructions / skills 走 PR；关掉不撤销已做的改动（可用 · active）
- [[agent-memory-lifecycle-c08]] 后台自我整理的范围和成本由上游的记忆范围决定——组织开 Dreaming 即覆盖 Repository access 圈定的全部仓库，按运行次数计费、空跑也算（可用 · active）
- [[agent-memory-lifecycle-c09]] 记忆不授予任何权限——跨任务的结论不能当作"上次已经批准过"，可变事实使用前用当前有权限的工具重新核对；从失败中学习要过固定检查、agent 自评不算数（可用 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 2 条：修订 1（c06）、确认 1（c09）
- 2026-11-18：出现第二个实现样本（AKS 常驻 agent 实现的私有记忆 skill），新增"记忆不授予权限"一条；"使用前核对"在两个独立实现中都成立，但首条 Claim 的投票与过期机制仍只有 GitHub Copilot 一家，置信度暂不调。

- 2026-11-03 harvest 倾向先作 Claim 注入 [[claude-code-memory-system]]（仅一篇来源），2026-11-04 用户裁决单独建页——它是 agent 记忆的通用机制（核对、投票、过期、写权限），而 claude-code-memory-system 讲的是 Claude Code 的分层与提权，二者维度不同。目前只有 GitHub Copilot 一个实现样本，出现第二个产品或论文的同类机制后复核置信度。
- "自我改进的门控位置"（`online-vs-offline-self-improvement-gate`）未单独建页，作为 Claim 注入 [[recursive-self-improvement]]。
- 2026-11-07：注入 GitHub Copilot 系列 03 两条 Claim（回滚不对称、整理范围与成本由记忆范围决定）；实现样本仍只有 GitHub Copilot 一家，置信度暂不上调。

## 关联概念


## 来源日记

- [[2026-11-03-周二]] — GitHub Copilot 系列 02 成文
- [[GitHub-Copilot系列02：Memory、Dreaming与自我改进]] — 两类记忆、生命周期、写入过滤、各入口读写差异、Dreaming 三类 dream、三方记忆方案对照
- [[2026-11-06-周五]] — GitHub Copilot 系列 03 成文
- [[GitHub-Copilot系列03：Memory与Dreaming的分层配置]] — Dreaming 三类能力的前提与生效方式、开启范围与计费、关掉不回滚
- [[AKS-Agent-Runtime系列12：常驻实例与会话调度]] — 常驻实现的私有记忆五条规矩、团队 Skills 发布

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 agent-memory-lifecycle `part-of` github-copilot｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 ffdfb5d9
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 agent-memory-lifecycle `part-of` agent-runtime；去掉关系 agent-memory-lifecycle `part-of` recursive-self-improvement｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 587b9a1f
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜去掉关系 agent-memory-lifecycle `contrasts` claude-code-memory-system｜—｜退役关系 [[agent-memory-lifecycle]] `contrasts` [[claude-code-memory-system]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 da39a3ee
