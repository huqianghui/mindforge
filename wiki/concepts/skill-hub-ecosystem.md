---
title: "Skill Hub Ecosystem"
created: "2026-04-11"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - claude-code
  - skill
  - plugin
  - agent
aliases:
  - "Skill Hub"
  - "Plugin Hub"
  - "Coding Agent 插件生态"
related:
  - "[[azure-copilot-ecosystem]]"
  - "[[claude-code-extension-system]]"
---

# Skill Hub Ecosystem

## 摘要

Coding Agent（如 Claude Code）的 Skill/Plugin 生态正在快速发展，多个社区平台提供不同定位的扩展方案。主要玩家包括 OpenClaw（社区 Skill 数千至上万，安全审计发现不少恶意 skill）、Superpowers（内置 Skill 工具系统）、GStack（命令行增强）等。生态仍处于早期整合阶段，各平台定位差异明显。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[skill-hub-ecosystem-c01]] ClawHub 是 OpenClaw 的 Skill 注册中心——规模数千至上万，且有恶意 skill 风险（可用 · active）
- [[skill-hub-ecosystem-c02]] gstack、Superpowers、Compound Engineering 分工不重叠——Superpowers 管"怎么想"（方法论流程），gstack 管"做不做、动得了"（产品决策与浏览器、QA、发布），CE 管"记住"（每次把经验写回知识库）；先选一个主框架，再叠加（待验证 · active）
- [[skill-hub-ecosystem-c03]] 企业级 skill hub 的护城河是独占数据，不是架构——表现层、编排层、执行层三层谁都能搭，Accio Work 的差异来自平台自有的交易、搜索与排序数据，外部 agent 操作同样的页面也拿不到（可用 · active）
- [[skill-hub-ecosystem-c04]] 企业 skill hub 适合"显式启用、隐式调用"——用户决定 agent 能干什么、agent 决定当前该用哪个；skill 按业务场景而不是按 API 封装，执行可以是任意自动化流程（待验证 · active）
- [[skill-hub-ecosystem-c05]] 在通用底座上做行业方案，没有独占数据时护城河只剩一个——行业 know-how 封装进 skill 的深度；"能连上业务系统"不是价值，"连上之后自动做出有用的事"才是（待验证 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c03）
- 2026-11-24：/extract-knowledge 厚度补抽第二批：Accio Work +2（显式启用隐式调用、没有独占数据时的护城河）。
- 2026-11-16：完备性补抽 [[Accio-Work：阿里跨境AI-Agent工作台解读]]，新增 1 条 Claim。
- 2026-11-16：完备性补抽两篇外部参考，三大框架一条由 0.3 stale 修订为 0.5 active，范围收窄为 gstack / Superpowers / CE，Hermes 移出。
（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 1
- 2026-12-21：按冲突 #7 修订摘要：OpenClaw 社区 Skill 由"2800+"改为"数千至上万"，与 [[skill-hub-ecosystem-c01]] 的 11-07 降级结论一致

## 关联概念


## 来源日记

- [[Accio-Work：阿里跨境AI-Agent工作台解读]] — 企业级 Skill Hub 的三层架构与护城河
- [[Gstack、Superpowers与Compound-Engineering对比]] — gstack / Superpowers / CE 的分工与组合流程（外部参考）
- [[Claude-Code双插件搭配：superpowers与gstack]] — superpowers 是大脑、gstack 是手脚（外部参考）
- [[2026-04-11-周六]] — 社区 Skill Hub 和 Plugin Hub 生态调研
- [[2026-04-13-周一]] — 调查和学习 gstack 任务

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 skill-hub-ecosystem `part-of` claude-code-extension-system｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 55cf481d
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 skill-hub-ecosystem `contrasts` azure-copilot-ecosystem｜—｜改为候选 [[skill-hub-ecosystem]] `contrasts` [[azure-copilot-ecosystem]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 453f7a1b
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 skill-hub-ecosystem `contrasts` azure-copilot-ecosystem｜—｜退役 [[skill-hub-ecosystem]] `contrasts` [[azure-copilot-ecosystem]]：不是二选一，用户判断层面不同：官方与社区互补；整页 part-of 也不准（2026-12-28 /evolve-wiki 逐条确认）｜校验 da39a3ee
