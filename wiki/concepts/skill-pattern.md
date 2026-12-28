---
title: "Skill Pattern"
created: "2026-04-13"
updated: "2026-11-23"
tags:
  - wiki
  - concept
  - google
  - skill
  - cognitive-architecture
aliases:
  - "Skill"
  - "Agent Skill"
  - "Google Five Skill Patterns"
  - "Skill 认知模式"
related:
  - "[[skill-runtime]]"
  - "[[agent-paradigms]]"
  - "[[harness-engineering]]"
  - "[[presentation-preparation]]"
  - "[[presentation]]"
  - "[[claude-code-extension-system]]"
---

# Skill Pattern

## 摘要

Google 定义的五种 Skill Pattern 构成 Agent 的认知架构：Level 0 = Tool Wrapper（知识获取）、Level 1 = Generator + Reviewer（输出控制）、Level 2 = Inversion（输入控制）、Level 3 = Pipeline（流程控制）。Skill 与 Tool 本质不同——Tool 是确定性函数，Skill 是可复用的认知模式（"思考 + 执行结构"）。Skill Pattern 和 Agent Pattern 是两个正交系统。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[skill-pattern-c01]] Skill 与 Tool 本质不同（待验证 · active）
- [[skill-pattern-c02]] 五种 Skill Patterns 构成分层控制模型（待验证 · active）
- [[skill-pattern-c03]] Skill Pattern 和 Agent Pattern 是两个正交系统（待验证 · active）
- [[skill-pattern-c04]] Inversion 模式是需求分析和架构设计阶段的关键模式（待验证 · active）
- [[skill-pattern-c05]] Skill 的核心价值是让模型"看到正确信息"（待验证 · active）
- [[skill-pattern-c06]] SKILL.md 是被 agent 当指令读的文本，恶意指令可以藏在里面；只靠规则扫描或只靠 LLM 判断都会大量误报，要加上执行期的行为证据（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-zero-c05]] SKILL.md 已成多家主流 agent/IDE 采纳的跨平台开放标准（可用 · active）
- [[azure-copilot-ecosystem-c08]] Foundry Agents 侧 Skill 加载三路径均未文档化打通——toolbox 不可变版本 + 显式 publish 是治理特征（可用 · outdated）
- [[claude-code-extension-system-c01]] 自定义 Command 已并入 Skill——扩展体系是 Skill 加 Agent，Plugin 负责打包分发（可用 · active）
- [[claude-code-extension-system-c05]] 入口和执行分开：Command（现为 Skill）做入口，Agent 做隔离执行——把长规范塞进入口会占满主会话上下文、不能限工具、也不能被别处复用（待验证 · active）
- [[computer-use-c05]] Skill 是说明书、Runtime 才是手脚——CLI/App 共享 Skill 发现机制但执行 runtime 不对等（已验证 · active）
- [[continual-self-improving-ai-c06]] skill 应「用完即消失」——Agent 应「成为技能」而非「依赖技能」（可用 · active）
- [[foundry-agent-service-c05]] Foundry 的 skill 是文本而不是可执行代码，能不能用 skill、怎么装进上下文取决于 harness 归谁——换上 Copilot harness 的 Prompt Agent 才能直接挂 skill（可用 · active）
- [[foundry-agent-type-selection-c05]] Skill 支持是 Runtime 归属主线的新证据——Prompt Agent 文档级矛盾，根因是 harness 控制权（可用 · active）
- [[harness-engineering-c18]] 外层 Harness 框架 Skill 化收敛——复杂度没有消失，而是沉到宿主与模型两端（可用 · active）
- [[harness-portability-spectrum-c01]] 离模型越近越可移植——skill/MCP 高、prompt 中、subagent/hook/command 低（待验证 · active）
- [[harness-portability-spectrum-c02]] skill 是唯一跨 harness 可移植的资产载体——Superpowers 多宿主 bootstrap 实证（可用 · active）
- [[harness-portability-spectrum-c04]] 纯文本资产的维护成本低一个量级——收敛到 skill 后测试从"跑代码"变成"eval campaign"（待验证 · active）
- [[hermes-agent-c01]] Hermes Skill 自动生成由复杂任务、错误恢复、用户纠正等事件触发，非 cron 定时（可用 · active）
- [[hermes-agent-c02]] Curator 系统管理 Agent 自动创建的 Skill 生命周期（active → stale → archived）（可用 · active）
- [[hermes-agent-c03]] Hermes 支持手动触发 Skill 生成（skill_manage 工具 + CLI + 对话指令）（可用 · active）
- [[hermes-agent-c04]] Hermes 的 Skill Validation（自动化质量检查）尚未完善（Issue #416）（可用 · active）
- [[presentation-preparation-c02]] 这套准备流程适合做成"先提问、确认再往下"的分阶段 skill，放在 PPT 生成之前（待验证 · active）

**说明本页关联的 Claim**

- [[foundry-agent-service]] `uses` 本页：[[foundry-agent-service-c05]]
- [[harness-engineering]] `uses` 本页：[[harness-engineering-c18]]
- [[hermes-agent]] `uses` 本页：[[hermes-agent-c01]]、[[hermes-agent-c02]]、[[hermes-agent-c03]]、[[hermes-agent-c04]]
- [[presentation-preparation]] `implements` 本页：[[presentation-preparation-c02]]
- 本页 `part-of` [[claude-code-extension-system]]：[[claude-code-extension-system-c01]]、[[claude-code-extension-system-c05]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-23：知识差距分析 2026-11-23 落实，新增"恶意 skill 检测"一条（已读全文）。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 5

## 关联概念

- [[skill-runtime]] — `grounds` Skill Pattern 是 Skill Runtime 的认知架构基础
- [[claude-code-extension-system]] — `part-of` Command 已并入 Skill，扩展体系是 Skill 加 Agent、Plugin 负责打包分发
- [[agent-paradigms]] — `part-of` Skill 模式是 agent 认知架构里封装单项能力的那一层，与 ReAct 等整体范式正交、可同时用

## 来源日记

- [[从Skill-Pattern到Agent-Runtime]] — Google 五种 Skill Pattern 全面解析

## 修改记录

- 2026-12-25 13:29｜人工（/edge-claims 确认）｜去掉关系 skill-pattern `grounds` harness-engineering｜—｜退役关系 [[skill-pattern]] `grounds` [[harness-engineering]]：harness-engineering-c18 说的是 harness 框架 Skill 化，方向应为 harness-engineering uses skill-pattern｜校验 21fe6a99
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜批准关系 [[skill-pattern]] `grounds` [[skill-runtime]]｜—｜批准关系 [[skill-pattern]] `grounds` [[skill-runtime]]：Skill 模式是 Skill Runtime 的前提（2026-12-25 第三轮）｜校验 21fe6a99
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 skill-pattern `contrasts` agent-paradigms｜—｜改为候选 [[skill-pattern]] `contrasts` [[agent-paradigms]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 2f48ec3c
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜新增关系 skill-pattern `part-of` agent-paradigms；去掉候选 skill-pattern `contrasts` agent-paradigms｜—｜退役 [[skill-pattern]] `contrasts` [[agent-paradigms]]：正交互补不是二选一，用户裁决改为 skill-pattern part-of agent-paradigms（2026-12-28 /evolve-wiki 逐条确认）；批准关系 [[skill-pattern]] `part-of` [[agent-paradigms]]：用户裁决：原 contrasts 改为 part-of（2026-12-28 /evolve-wiki 逐条确认）｜校验 0e120264
