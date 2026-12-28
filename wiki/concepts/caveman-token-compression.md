---
title: "Caveman Token Compression"
created: "2026-04-30"
updated: "2026-12-06"
tags:
  - wiki
  - concept
  - token-compression
  - prompt-engineering
  - claude-code
  - LLM
  - skill
aliases:
  - "Caveman"
  - "Caveman Skill"
related:
  - "[[context-engineering]]"
  - "[[harness-engineering]]"
  - "[[model-routing]]"
  - "[[rtk-token-compression]]"
  - "[[skill-pattern]]"
---

# Caveman Token Compression

## 摘要

Caveman 是一个面向 40+ AI 编程代理的对话压缩技能插件（Skill），通过精心设计的系统提示规则让 LLM 在同一次推理中直接生成简洁回复——删除冠词、填充词、客套话，仅保留技术实质内容。其本质不是后处理过滤器，而是**工程化的 Prompt Engineering 方案**：利用 LLM 自身的指令遵循能力，在零额外 API 调用的前提下实现输出 token 平均 65% 的压缩。

Caveman 的创新在于三个层面：(1) "人设 + 结构化规则"比简单的"请简洁回答"效果好得多；(2) Hook 系统将 Prompt Engineering 持久化为跨会话的自动化能力；(3) caveman-compress 一次压缩记忆文件，多次受益。但其适用边界需注意：在需要深度推理的复杂任务上，简洁约束可能损害性能。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[caveman-token-compression-c01]] Caveman 输出压缩零额外 API 调用，平均节省 65% output tokens（可用 · active）
- [[caveman-token-compression-c02]] Caveman 六档压缩级别覆盖从温和到极致的场景（可用 · active）
- [[caveman-token-compression-c03]] Auto-Clarity 安全阀在高风险场景自动恢复详细输出（可用 · active）
- [[caveman-token-compression-c04]] Caveman 通过三重防线解决长对话中的风格回退问题（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[rtk-token-compression-c04]] RTK 与 Caveman 完全互补，可同时启用覆盖全链路 token 优化（可用 · active）
- [[three-layer-token-optimization-c02]] Bash 命令密集的会话里 RTK 的绝对节省量大于 Caveman（可用 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[rtk-token-compression]]：[[rtk-token-compression-c04]]
- [[rtk-token-compression]] `contrasts` 本页：[[rtk-token-compression-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——修订 1（三重防线：状态层改为按会话的 mode 文件，补 SessionStart / SubagentStart 与 reinforce 开关；上次 2026-11-07 待定、12-06 Loop⑥ 已查到需修订）
- 2026-04-30：首次系统研究。官方宣称 75% 节省与独立测试 13%--21% 存在差异——取决于基线是否已有简洁指令。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 2、待定 2
- 2026-12-06：/loop-revalidate（Loop⑥）——确认 1（Auto-Clarity 按官方 SKILL.md，0.7→0.8）；"三重防线"状态文件一层已改为按会话的 `.caveman-sessions/<id>.mode`、`.caveman-active` 只作旧版镜像，需修订，因待审区积压未提，仍为 stale

## 关联概念

- [[rtk-token-compression]] — `contrasts` Caveman 压缩 output tokens（LLM 回复），RTK 压缩 input tokens（工具输出），两者互补
- [[context-engineering]] — `implements` Caveman 是 Context Engineering 在输出侧的实践（候选）
- [[three-layer-token-optimization]] — `part-of` 三层压缩（compact / RTK / Caveman）里压缩模型输出的一层
- [[skill-pattern]] — `implements` Caveman 是 Skill Pattern 的典型实例——通过 SessionStart Hook 注入能力
- [[model-routing]] — `contrasts` Caveman 压缩 LLM 输出（减 token 数量），模型路由不动内容只换便宜模型执行（降单价）

## 来源日记

- [[2026-04-28-周二]] — 首次研究 Caveman 与 RTK 对比
- [[2026-04-30-周四]] — 安装试用 Caveman，产出深度解析文章
- [[Caveman系列01：深度解析]] — 完整机制分析
- [[Caveman系列02：与RTK对比]] — 系统性对比

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 caveman-token-compression `part-of` three-layer-token-optimization；去掉关系 caveman-token-compression `part-of` harness-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 dfd95050
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[caveman-token-compression]] `contrasts` [[model-routing]]｜—｜批准关系 [[caveman-token-compression]] `contrasts` [[model-routing]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 dfd95050
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 caveman-token-compression `implements` context-engineering｜—｜改为候选 [[caveman-token-compression]] `implements` [[context-engineering]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 51faa2be
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[caveman-token-compression]] `implements` [[skill-pattern]]｜—｜批准关系 [[caveman-token-compression]] `implements` [[skill-pattern]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 51faa2be
