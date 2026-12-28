---
title: "Harness 可移植性分层"
created: "2026-08-30"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - harness
  - skill
  - portability
aliases:
  - "harness-portability-spectrum"
  - "跨 harness 可移植性"
related:
  - "[[agent-harness]]"
  - "[[harness-engineering]]"
  - "[[model-harness-codesign]]"
  - "[[skill-runtime]]"
  - "[[agent-infra-three-layers]]"
---

# Harness 可移植性分层

## 摘要

跨 harness 可移植性分层描述 agent 资产在更换宿主（Claude Code / Codex / Copilot / Foundry…）时的存活能力，规律一句话：**离模型越近越可移植**。skill（纯文本指令）与 MCP（协议标准）可移植性高；instructions/system prompt 中等（各平台注入方式不同）；subagent、hook、command、plugin 可移植性低（深度绑定特定 harness 的事件模型与实现细节）。

该分层最初作为 Claim 归口 [[harness-engineering]]（2026-08-04 HOLD），此后三处独立论证使其升格建页：① Copilot Studio 三 harness 产品证据（同一需求换 harness 要重建 agent、跑出不同行为）；② Vibe Coding 系列14 以可移植性为主轴论证 Harness 框架的 Skill 化收敛（Superpowers 三版本目录实证）；③ Computer Use 系列六的 runtime 维度补充（Skill 跨宿主可发现≠可执行）。它是 agent 资产投资决策的基础判据：**资产应优先沉淀在可移植层**。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[harness-portability-spectrum-c01]] 离模型越近越可移植——skill/MCP 高、prompt 中、subagent/hook/command 低（待验证 · active）
- [[harness-portability-spectrum-c02]] skill 是唯一跨 harness 可移植的资产载体——Superpowers 多宿主 bootstrap 实证（可用 · active）
- [[harness-portability-spectrum-c03]] 可移植性有两个维度——文本可发现性 ≠ runtime 可执行性（待验证 · active）
- [[harness-portability-spectrum-c04]] 纯文本资产的维护成本低一个量级——收敛到 skill 后测试从"跑代码"变成"eval campaign"（待验证 · active）
- [[harness-portability-spectrum-c05]] "搬家工具"成为产品类目——切换成本真实存在但正在被工程化消解，越靠近模型的资产越容易搬（待验证 · active）
- [[harness-portability-spectrum-c06]] harness 与 runtime 是否绑死只看一条——harness 是不是平台自己的代码；不是的话一个 runtime 可托管多种 harness、一种 harness 可跑在多个 runtime（待验证 · active）
- [[harness-portability-spectrum-c07]] 一个控制面托管多种编码 CLI 时，模型协议差异可以压到网关一层——Claude Code 的 Messages 经网关转成 Responses 调 GPT 模型实测可用，同一修 bug 任务与原生 Codex 看不出差别（已验证 · active）
- [[harness-portability-spectrum-c08]] harness 跑进无人值守的沙箱前要逐项排它自己的自保检查——Claude Code 在 root 下拒绝跳过权限确认、需显式 `IS_SANDBOX=1`；不认识的模型名按默认上下文窗口算，会影响压缩时机（已验证 · active）

**说明本页关联的 Claim**

- 本页 `extends` [[agent-harness]]：[[harness-portability-spectrum-c02]]、[[harness-portability-spectrum-c06]]、[[harness-portability-spectrum-c08]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：修订 1（c05）
- 2026-08-30：升格建页（用户裁决）。2026-08-04 HOLD 于 harness-engineering 页内 Claim；复核阈值"第 2 篇独立引用"被系列14（08-20）与 Computer Use 系列六（08-29）两次命中后解除。harness-engineering 页保留原始 Claim（Copilot Studio 证据），本页作分层判据的归口页并补 runtime 维度精确化。
- 2026-09-04：注入首批续证——五平台横评的"搬家工具成产品类目"市场侧实证（建页后第 4 处独立来源）。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 1、待定 2、长效 2
- 2026-11-14：AKS Agent Runtime 系列 03/08 注入两条——一个控制面经网关协议转换托管 Messages 与 Responses 两类 harness 的实测，以及无人值守沙箱下 harness 自保检查的适配。
- 2026-11-29：/loop-revalidate（Loop⑥）——确认 1（文本可发现 ≠ runtime 可执行，本机 App 与 standalone CLI 实查）；"搬家工具成为产品类目"拟降级（官方导入已能迁 hooks / plugins / subagents），进 LOOP_STATE 待审
- 2026-12-21：[[harness-portability-spectrum-c06]] 按冲突 #10 把 Copilot Studio 的三分运行时映射标为 2026-10 口径，补官方现列三种 harness；[[agent-platform-c01]] 同步

## 关联概念

- [[agent-harness]] — `extends` harness 资产换宿主能否存活；harness 与 runtime 是否绑死看是不是平台自己的代码
- [[harness-engineering]] — `part-of` 可移植性分层是 harness 资产投资决策的一个判据维度，原始 Claim 归口该页
- [[skill-runtime]] — `uses` scripts 断层与 runtime 依赖问题界定了 skill 可移植性的下界（候选）
- [[model-harness-codesign]] — `constrains` 第一方绑定路线的服务端工具全家桶（runtime 私有接口）天然压低跨 harness 可移植性

## 来源日记

- [[2026-08-20-周四]] — 系列14 成文（SDLC framework Skill 化收敛调查）
- [[2026-08-29-周六]] — Computer Use 系列六成文（Skill 可见但 runtime 缺失实测）
- [[Agent基础设施系列04：Framework层与三层串联]] — harness 是否平台代码决定与 runtime 是否绑死（2026-11-02）
- [[AKS-Agent-Runtime系列08：模型接入层]] — Messages → Responses 网关转换、Claude Code 与 Codex 对照、IS_SANDBOX（2026-11-13）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 harness-portability-spectrum `part-of` harness-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 17c858be
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[harness-portability-spectrum]] `constrains` [[model-harness-codesign]]｜—｜批准关系 [[harness-portability-spectrum]] `constrains` [[model-harness-codesign]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 17c858be
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 harness-portability-spectrum `contrasts` agent-infra-three-layers｜—｜改为候选 [[harness-portability-spectrum]] `contrasts` [[agent-infra-three-layers]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 a3f59aea
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 harness-portability-spectrum `uses` skill-runtime｜—｜改为候选 [[harness-portability-spectrum]] `uses` [[skill-runtime]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 226d041c
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 harness-portability-spectrum `contrasts` agent-infra-three-layers｜—｜退役 [[harness-portability-spectrum]] `contrasts` [[agent-infra-three-layers]]：不是二选一，用户判断层面不同：同一问题（harness 能否搬）的两个切面；原两侧各写一次（2026-12-28 /evolve-wiki 逐条确认）｜校验 0fda7225
