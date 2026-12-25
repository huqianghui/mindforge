---
title: "Context Engineering"
created: "2026-04-13"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - context
  - ai-engineering
  - mcp
aliases:
  - "Context Engineering"
  - "上下文工程"
related:
  - "[[model-context-protocol]]"
  - "[[context7]]"
  - "[[cybernetics-agent-design]]"
  - "[[harness-engineering]]"
  - "[[claude-code-memory-system]]"
  - "[[rag-architecture-comparison]]"
---

# Context Engineering

## 摘要

Context Engineering 是从 Prompt Engineering 的正式演进——Prompt Engineering 关注"对模型说什么"，Context Engineering 治理"模型响应时知道什么"。LLM 性能限制很少源于模型本身缺陷，更多是不完整、不一致或不相关的上下文造成的。成熟 AI 系统架构应有 Context Engineering Layer（认知核心）和 Tool Interaction Layer（MCP 服务器），两者各司其职。Context Engineering 是"操作系统"，MCP 是"USB-C 接口"。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[context-engineering-c01]] LLM 性能限制通常是上下文问题而非模型缺陷（待验证 · active）
- [[context-engineering-c02]] Context Engineering 是 Prompt Engineering 的正式演进（待验证 · active）
- [[context-engineering-c03]] Context window 应被视为 LLM 的"RAM"（待验证 · active）
- [[context-engineering-c04]] Context Engineering 是"操作系统"，MCP 是"USB-C 接口"（待验证 · active）
- [[context-engineering-c05]] MCP 标准化为未来 AI "App Store" 生态奠基（可用 · active）
- [[context-engineering-c06]] AI 的可持续竞争优势来自上下文环境而非模型本身（待验证 · active）
- [[context-engineering-c07]] 把上下文当一条供应链来看——取料、加工、库存、即时检索、最后装配五段，任何一段出问题都会传到输出，最后一段的提示模板补不了前面的过期数据或错误检索（待验证 · active）
- [[context-engineering-c08]] 上下文压缩是否有损，取决于任务状态存在哪里——进度已经落在外部环境里的任务几乎无损，状态只在上下文里的任务越压越差，而且压缩不只会漏信息，还会改写信息（可用 · active）
- [[context-engineering-c09]] 压缩照做、另存一份只追加的完整日志、需要细节时 grep 回来——比纯摘要和观察遮蔽准确得多，token 开销多数情况下接近（待验证 · active）
- [[context-engineering-c10]] Claude Code 的上下文按固定顺序组装，长任务里压缩几乎必然发生——要长期有效的信息写进文件，不要只留在对话里（待验证 · active）
- [[context-engineering-c11]] 上下文能填满不代表应该填满——长会话有两种失败：上下文耗尽丢掉进度、模型高估完成度提前收工；对策是分层加载、按工作区裁剪 MCP、把插件开关当上下文开关（待验证 · active）
- [[context-engineering-c12]] 空间本身也可以是上下文——Huabu 把节点的位置、大小、分组（Frame）和连线一起交给 Agent，Agent Node 放进哪个 Frame 就从那里出发理解任务，不用再写"请参考以下材料"（可用 · active）
- [[context-engineering-c13]] 让工作跨会话延续的单位有四种，按"靠什么组织工作"区分——ChatGPT project 围绕一组对话，Codex 的 local project 围绕本地目录，Copilot app 的 Projects 围绕一个持续推进的目标并负责调度，Huabu 的 Space 围绕一个问题、管资料之间的关系（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[harness-engineering-c01]] Harness Engineering 是 Prompt Engineering 和 Context Engineering 的超集（待验证 · active）
- [[model-context-protocol-c02]] MCP 标准化的是 agent 与环境之间的"观察"和"行动"，不是决策——读 resources 是观察、调 tools 是行动，判断与决定仍归 harness 和上下文工程（待验证 · active）

**说明本页关联的 Claim**

- 本页 `part-of` [[harness-engineering]]：[[harness-engineering-c01]]
- 本页 `uses` [[model-context-protocol]]：[[context-engineering-c04]]、[[context-engineering-c11]]
- [[model-context-protocol]] `contrasts` 本页：[[context-engineering-c04]]、[[model-context-protocol-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-13：/extract-knowledge 收入 PKC 系列 03：新增"空间本身也可以是上下文"与"跨会话延续的四种组织单位"两条，Huabu 手册与三家文档逐项核对（ChatGPT project 的 Sources 部分未核）。Huabu 作产品证据，不单独建页。
- 2026-11-24：/extract-knowledge 厚度补抽 Agentic Engineering：新增"上下文腐化的两种失败与三类对策"一条。
- 2026-11-24：/extract-knowledge 厚度补抽 Claude Code 系列 01：新增"上下文组装顺序与关键信息写文件"一条，与压缩适用条件那条互相印证。
- 2026-11-23：知识差距分析 2026-11-23 落实，新增上下文压缩两条（CompAct-Bench + You don't need long context；GrepMem），三篇均已读全文；两篇"压缩是否有损"的结论表面相反，按"任务状态存在哪里"统一。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 5

## 关联概念

- [[model-context-protocol]] — `uses` MCP 本身的定义与 runtime 落点
- [[harness-engineering]] — `part-of` Context Engineering 是 Harness Engineering 的子集
- [[context7]] — `uses` Context7 是 Context Engineering 的文档层工具
- [[cybernetics-agent-design]] — `implements` Context 管理是共轭变换（表示层设计）的工程实践（候选）
- [[agent-search-tools]] — `uses` 信息获取靠 Agent 搜索工具；工具本身属于工具交互层

## 来源日记

- [[00-Full-Article]] / [[Context-Engineering-vs-MCP-MOC]] — Context Engineering vs MCP 全文与章节导航
- [[01-Defining-the-Modern-AI-Interaction-Paradigm]] — 从 prompt engineering 到上下文的演进动因
- [[02-Context-Engineering]] — 定义、技术工具箱、上下文供应链
- [[03-Model-Context-Protocol]] — MCP 架构与三种原语（MCP 本身的论断归口待建的 MCP 页）
- [[98-Conclusion]] — 学科与协议互补：CE 是认知架构、MCP 是标准化的神经系统
- [[Context-Engineering-vs-Model-Context-Protocol]] — CE vs MCP 关系辨析
- [[04-A-Comparative-Framework]] — 操作系统与 USB-C 比喻
- [[05-Strategic-Implications-and-Future-Outlook]] — 战略展望
- [[Claude-Code系列01：核心概念与设计哲学]] — 上下文组装顺序、压缩的触发与对策
- [[Agentic-Engineering：质量与成本一体化]] — 上下文腐化、分层加载与 MCP 裁剪
- [[PKC系列03：Huabu与知识库的研究工作台]] — 空间上下文、跨会话延续的四种组织单位

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 context-engineering `uses` agent-search-tools｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 6679da34
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 context-engineering `part-of` harness-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 6679da34
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜改回候选 context-engineering `implements` cybernetics-agent-design｜—｜改为候选 [[context-engineering]] `implements` [[cybernetics-agent-design]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1284fb72
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜去掉关系 context-engineering `uses` claude-code-memory-system｜—｜退役关系 [[context-engineering]] `uses` [[claude-code-memory-system]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0d52c543
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[context-engineering]] `uses` [[context7]]｜—｜批准关系 [[context-engineering]] `uses` [[context7]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0d52c543
