---
title: "Three-Layer Token Optimization"
aliases:
  - "三层 Token 优化策略"
  - "compact / RTK / Caveman"
created: "2026-04-30"
updated: "2026-11-07"
tags:
  - wiki
  - method
  - token-optimization
  - claude-code
  - LLM
  - cost-optimization
method_type: "layered-strategy"
related_concepts:
  - "[[caveman-token-compression]]"
  - "[[context-engineering]]"
  - "[[harness-engineering]]"
  - "[[rtk-token-compression]]"
related_methods: []
---

# Three-Layer Token Optimization（三层 Token 优化策略）

## 摘要

AI Coding Agent 的 token 消耗来自三个方向：LLM 回复（output）、工具命令输出（input）、对话历史累积（context window）。三层 Token 优化策略通过在每一层部署专门工具——Caveman（输出层）、RTK（中间层）、/compact（输入层）——实现全链路 token 压缩，三者作用于完全不同的数据流，可同时启用互不干扰。

以一次 30 分钟 Claude Code 会话估算：无优化 ~130,900 tokens → 三层联合优化 ~28,586 tokens（总节省 ~78%）。

## 适用条件

- **前置依赖**：使用 Claude Code 或类似 AI Coding Agent；需安装 RTK（Rust binary）和 Caveman（Skill 插件）
- **适用场景**：日常开发（问答+命令执行混合场景）、长期项目频繁新建会话、token 成本敏感的团队
- **不适用场景**：需要深度推理的复杂任务（应关闭 Caveman）、纯对话无命令执行（RTK 无效）、教学/文档撰写（Caveman 不适合）

## 步骤

### Step 1: 部署 Layer 1——/compact（对话历史压缩）

- **输入**：累积的对话历史
- **操作**：使用 Claude Code 内置 `/compact` 命令将冗长对话压缩为摘要，保留决策链条和关键上下文
- **输出**：压缩后的对话上下文
- **判断标准**：简单 Bug 修复 -93%，新功能开发 -73%，模块创建 -79%

### Step 2: 部署 Layer 2——RTK（工具输出压缩）

- **输入**：shell 命令原始输出（git status、cat、test runner 等）
- **操作**：安装 RTK（`brew install rtk && rtk init --global`），通过 PreToolUse Hook 透明拦截命令输出，执行智能过滤/分组/截断/去重
- **输出**：压缩后的命令输出（~80% 节省）
- **判断标准**：`rtk gain` 查看 token 节省统计

### Step 3: 部署 Layer 3——Caveman（LLM 输出压缩）

- **输入**：LLM 回复内容
- **操作**：安装 Caveman Skill，SessionStart Hook 自动注入风格约束规则；选择压缩级别（Lite/Full/Ultra）
- **输出**：精简的 LLM 回复（平均 -65%）
- **判断标准**：状态栏 badge 显示 [CAVEMAN] 模式

### Step 4: 压缩记忆文件（一次性优化）

- **输入**：CLAUDE.md 等项目记忆文件
- **操作**：`/caveman:compress CLAUDE.md`，Python 脚本 + Claude API 重写为精简格式
- **输出**：压缩后的记忆文件（平均 -46%），原始文件备份为 `.original.md`
- **判断标准**：每次新会话自动节省记忆文件 token 消耗

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| 需要深度推理（复杂架构/算法） | 关闭 Caveman，RTK 保持 | Caveman 可能损害推理性能，RTK 不影响推理质量 |
| 纯对话无命令执行 | 仅用 Caveman | RTK 在无 shell 命令时无法发挥作用 |
| 调试定位问题 | 先关 Caveman 再查 RTK tee 日志 | 获取完整未过滤信息 |
| 已有简洁指令的结构化任务 | 用精简版 Caveman 规则（85 tokens） | 完整规则 552 tokens 可能抵消边际收益 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[three-layer-token-optimization-c01]] 三层优化联合节省约 78% 仅为单次会话估算，缺少 A/B 实测且被独立基准明显反驳（待验证 · active）
- [[three-layer-token-optimization-c02]] Bash 命令密集的会话里 RTK 的绝对节省量大于 Caveman（可用 · active）
<!-- CLAIMS:END -->

## 实践记录

### Practice: 2026-04-30 — Caveman + RTK 叠加测试

- **应用场景**：在 Claude Code 中同时启用 Caveman Full + RTK，进行日常开发
- **实际结果**：成功
- **偏差与调整**：按标准步骤执行，无偏差
- **经验教训**：两者互不干扰，可放心叠加使用
- **置信度影响**：初步验证，维持 0.7

## 关联概念

- [[context-engineering]] — `implements` 三层优化是 Context Engineering 的成本控制实践
- [[harness-engineering]] — `part-of` Token 优化是 Harness 工程的效率环节

## 关联方法

（暂无直接关联方法）

## 来源

- [[2026-04-28-周二]] — 首次研究 Caveman 与 RTK
- [[2026-04-30-周四]] — 叠加测试，产出对比文章
- [[Caveman系列02：与RTK对比]] — 系统性对比与联合使用分析

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 three-layer-token-optimization `part-of` harness-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 f385e641
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[three-layer-token-optimization]] `implements` [[context-engineering]]｜—｜批准关系 [[three-layer-token-optimization]] `implements` [[context-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f385e641
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[three-layer-token-optimization]] `uses` [[caveman-token-compression]]｜—｜批准关系 [[three-layer-token-optimization]] `uses` [[caveman-token-compression]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f385e641
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[three-layer-token-optimization]] `uses` [[rtk-token-compression]]｜—｜批准关系 [[three-layer-token-optimization]] `uses` [[rtk-token-compression]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f385e641
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 three-layer-token-optimization `uses` caveman-token-compression；去掉关系 three-layer-token-optimization `uses` rtk-token-compression｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 a8be6a28
