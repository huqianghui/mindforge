---
title: PKC 系列 03：Huabu 与知识库的研究工作台
description: 微软亚洲研究院开源的 Huabu 把人和 Agent 的协作放到一块二维画布上，节点的位置、分组和连线都会作为上下文交给 Agent；它自己不带模型，通过 ACP 接入已有的 Agent。桌面端的 Project 管的是同一件事的资料、会话和调度，Huabu 管的是资料之间的关系。我的 wiki 能回答知道什么、依据是什么、还缺什么，缺的是从发现差距到拿到证据这一段。值得借的有三点——从差距切出一小块图开工，让证据和结论并排，研究结果用一份可审阅的 Markdown 回到 Claim 流程。
created: 2026-12-11
tags:
  - huabu
  - pkc
  - llm-wiki
  - knowledge-graph
  - agent
  - acp
  - canvas
---

# PKC 系列 03：Huabu 与知识库的研究工作台

> **PKC 系列文章**
> 1. [PKC 系列 01：从日记到知识库](PKC系列01：从日记到知识库.md)（痛点分析与初步方案）
> 2. [PKC 系列 02：个人知识编译器进化](PKC系列02：个人知识编译器进化.md)（系统演进与实践）
> 3. **本文：Huabu 与知识库的研究工作台**（从发现差距到拿到证据）

写 [AGC 推理网关](../../Azure/Azure-Kubernetes-Service/AGC推理网关：托管边界与实测.md)那篇时，我留下了一个没验证完的问题：HTTPRoute 指向 InferencePool 之后，路由级的 timeout 不能配，Envoy 层的默认超时会不会把长时间的 SSE 流切断，文档里没有答案。文章里只能写"端到端测试时要专门验证"，等它进了 wiki，也只会是一条低置信度、待验证的 Claim。

真要接着查的时候，我需要找回的不只是相关的 wiki 页，还有当时为什么犹豫、哪份文档说了什么、哪个方向已经试过、还差哪一步。这些东西散在浏览器标签、几个 Agent 会话和终端记录里。wiki 管住了"知道什么"，"正在查什么"没有地方放。

微软亚洲研究院九月发布并开源的 [Huabu](https://github.com/microsoft/Huabu) 正好在做这一段。

## Huabu 是什么

Huabu 的基本单位是 **Space**，一块围绕一个问题或一个项目的无边界二维画布。网页、PDF、图片、笔记、草图、Agent 对话都是画布上的**节点**；节点之间可以拉**连线**，连线可以加标签、定方向；**Frame** 把相关节点框成一个有名字的区域。

[研究院的中文介绍](https://www.microsoft.com/en-us/research/articles/huabu?lang=zh-cn)里把流程分成收集（Collect）、组织（Organize）、执行（Act）三步，并且是循环的：Agent 的产出回到画布上，成为下一轮的素材。我觉得真正有意思的是"组织"这一步。团队的说法是"位置是信息，大小也是信息，和谁放在一起同样是信息"：Agent 读取节点内容的同时，也读取节点的位置、大小和连接关系。一个 Agent Node 放在某个 Frame 里，它就从周边节点和连线出发理解任务，不用我再写一段"请参考以下材料"。

和 Agent 打交道有三种方式，[Work with AI](https://microsoft.github.io/Huabu/docs/work-with-ai) 写得很清楚：

- **Chat** 只读，能看画布、读选中的材料、搜索，但不改画布；
- **Agent** 可以建节点、改内容、移动、分组、连线、删除；
- **Agent Node** 是放在画布上的一个对话，绑在它旁边的材料上，双击可以回到这个话题接着聊。

Agent 改画布时，改动会集中到对话框上方的审查卡片里，可以按住预览改之前的样子，逐条保留或撤销。研究院的说法是不强制逐条审核，但改动过程必须完整记录，否则人会失去对项目的掌控感。

还有两点和我的使用方式关系很大：

- **它不带 Agent，也不提供模型。** [External Agents](https://microsoft.github.io/Huabu/docs/ai/external-agents) 里列了自动识别的十种 ACP Agent，包括 GitHub Copilot、Claude Agent、Codex、Gemini，Claude 和 Codex 要装 ACP 适配器，光有原生 CLI 不行。Agent 带着自己的模型、工具、权限和账号进来，Huabu 提供画布上下文、对话界面和改动审查。
- **数据是本地纯文件。** [Data & Files](https://microsoft.github.io/Huabu/docs/space/data-and-backup) 写明每个 Space 是 Home 下的一个目录：`space.json` 存拓扑，每个节点一个带 YAML frontmatter 的 Markdown，Space 记忆和用户记忆都是 Markdown，各约 4KB，Skill 是 `SKILL.md`。Huabu 不向微软发遥测，但接入的模型服务方会收到画布内容。

目前它定位为研究和试验用途，安装包还没出，官方推荐从源码运行。

## 和桌面端的 Project 管的不是同一样东西

这一年各家桌面端都有了 Project，第一眼看上去和 Space 很像，都能让工作跨会话延续。区别在于打开以后，你靠什么组织工作：

| | 一个 Project 围绕什么 | 上下文怎么给 | 主要产出 |
|---|---|---|---|
| ChatGPT 桌面端 · ChatGPT project | 一组相关对话 | 上传的 Sources 和项目指令，不能直接访问本地目录 | 回答、文档 |
| ChatGPT 桌面端 · local project（Codex） | 一个或多个本地目录 | 主目录里的文件、`AGENTS.md` 和 Skill；worktree 隔离改动 | 代码改动 |
| GitHub Copilot app · Projects（public preview） | 一个持续推进的目标，可以跨多个 repo，也可以不选 repo | Library 里自己放的材料和 Agent 生成的产物 | 多个并行会话的结果、PR、定期任务 |
| Huabu · Space | 一个问题 | 选中的节点，加上位置、Frame 和连线 | 画布上整理好的结构，以及回到原位的 Agent 产出 |

前两种把同一件事的资料和会话放在一起（[ChatGPT Projects 文档](https://learn.chatgpt.com/docs/projects)）。Copilot app 又往前走了一步，管调度：给一个目标，它决定开几个会话，Overview 按"需要输入 / 有 PR / 进行中 / 已完成"分组，要人拍板的事集中在第一栏（[Copilot Projects 文档](https://docs.github.com/en/copilot/how-tos/github-copilot-app/working-with-projects)）。这三种都假设资料是一堆文件、任务是交付。

Huabu 管的是资料之间的关系，以及动手之前的判断。所以它们不冲突：Copilot 和 Codex 本来就在 Huabu 的接入列表里，Huabu 更像坐在这些 Agent 前面的一层工作台。

Obsidian 的 Canvas 我也一直在用（见 [Canvas 实践](../tool/picture/Canvas实践：从数字人到知识图谱.md)），空间摆放本身不新鲜。Huabu 多出来的是两件事：Agent 能把布局当作上下文来读，Agent 对画布的每处改动都能审查。

## 我的 wiki 缺的是哪一段

Mindforge 的 wiki 现在有 198 个节点、934 条关系、1,255 条 Claim（2026-12-09 生成的图谱）。每条 Claim 带着来源、置信度、状态和复核记录；差距追踪每期列出主题、优先级、建议动作，以及后来有没有落成 wiki 页。图谱按概念、方法、决策和关系类型筛选（三种图谱的区别见 [Obsidian 里的三种知识图谱](../graph/Obsidian里的三种知识图谱.md)）。

"发现差距 → 更新 Claim"这条路已经走通过。12 月 7 日的差距报告提到 GraphRAG 的开源仓库进入了维护模式，wiki 的说法落后了；12 月 9 日我对照 README 原文和索引方法文档复核了那条 Claim，把引文和日期写进了复核记录。

但这次顺利，是因为问题简单：一个事实、一份 README、一次核对。AGC 的 SSE 问题就不一样了，它的证据分三种——文档写了什么、实验观察到什么、方案里能对客户承诺什么——要跨好几天，中间还会分出两三个方向。这时候研究过程本身需要一个地方放，wiki 不适合放它：wiki 是长期记忆，要求单写入、结论有依据，不能乱；研究现场恰恰需要可以乱摆、可以并排放两种解释。

两者正好互补。wiki 的图谱是全局的，布局由力导向算法决定，位置不表达意思；Huabu 的 Space 围绕一个问题，位置有意思，但没有置信度、没有跨 Space 的关系，用完就散。一个负责发现和沉淀，一个负责中间的研究。

## 值得借的三点

**从差距切出一小块图，直接开工。** 选一个待验证的 Claim，带上相关的 wiki 节点、原始来源和反例，再给一个明确的问题，比如"这条结论适用于哪个版本和配置？"。全图负责帮我发现关联，小范围的材料负责让一次核查有边界。这和 Huabu 让 Agent 从所在 Frame 出发理解任务是一个道理：上下文不是越多越好，而是边界清楚。

**让证据和结论并排出现。** 官方资料、实测、反例、候选结论摆在同一处，显式标出"支持""限制适用范围""仍待验证"。Agent 查到的东西回到对应的位置，而不是堆在对话末尾。复核时我直接看证据和判断之间的连线，几天后接着做也不用从头回忆（[Work in a Space](https://microsoft.github.io/Huabu/docs/work-in-a-space)）。

**让研究结果回到现有的 Claim 流程。** 一次研究只需要交出一份可审阅的 Markdown：原论断、拟议改动、来源、适用条件、待验证项。我确认后，由现有的知识编译流程去改 Claim、关系或学习路径。Huabu 的改动审查和 wiki 的单写入原则在这里是一致的：Agent 提议，我决定，写入只走一条路。这样一次研究的成果，下一期的图谱和差距追踪还能接着用。

## 下一步从哪里切入

> [!NOTE]
> 写这篇时（2026-12-11）Huabu 的本地运行和 ACP 接入我还没有实测，下面是试验计划，结果出来后补在本节后面。

我不打算先把 Huabu 的功能做进 wiki，而是分三步，每一步的结果决定下一步做不做：

1. **先用现有工具做一次基线。** 就拿 AGC 的 SSE 问题，在 Obsidian Canvas 或一页 Markdown 里放四块：问题、已有证据、待验证分支、候选结论。一路让 Agent 核对公开文档和版本，一路拟定 SSE 的验证方法：持续输出的流，同样的服务配置，对比 InferencePool 和普通 Service 两条路径，记录响应持续时间、流怎么结束、首 token 时间。顺手记下几个数：给 Agent 交代了几次上下文，第二天恢复要多久，候选 Claim 多久能拿出来审。
2. **再用 Huabu 跑一个相近的公开问题。** 单独建一个 Home，只放公开资料和挑出来的 wiki 页，接 Codex 或 Copilot 中的一个。重点看它独有的东西是不是真省事：选中材料、把 Agent Node 放进 Frame，能不能少交代一次上下文；放两份措辞相近但版本不同的公开来源，Agent 能不能分清各自的适用条件；第二天打开，能不能更快说清"已知、待查、下一步"。
3. **用一份研究简报验证回写。** 字段就是上面那几项：差距主题和原 Claim、要回答的问题、证据（来源、版本或日期、支持 / 限制 / 反例）、候选结论、适用条件、仍待验证。把它交给现有的编译流程，看能不能打开每条证据、确定要改哪条 Claim、复查时能不能还原当时的判断。

两次试下来如果小范围材料加 Markdown 简报就够了，Mindforge 先加一个"从差距生成研究简报"的入口，从差距追踪页一键导出问题、相关节点、来源和验收条件，交给我已有的 Agent。只有在确实经常需要重排证据、并排比较分支、跨天恢复现场时，才值得做"在 Huabu 中打开"和回传候选结论的往返。到那一步也只走 Huabu 文档里有的入口和可审查的中间文件，不直接改它自己管理的 `space.json`。

## 相关阅读

- [PKC 系列 02：个人知识编译器进化](PKC系列02：个人知识编译器进化.md)——Claim、置信度和编译流程是怎么来的
- [Obsidian 里的三种知识图谱](../graph/Obsidian里的三种知识图谱.md)——显示器、数据生成器和自建图谱的区别
- [Canvas 实践：从数字人到知识图谱](../tool/picture/Canvas实践：从数字人到知识图谱.md)——Obsidian Canvas 的空间化整理
- [AGC 推理网关：托管边界与实测](../../Azure/Azure-Kubernetes-Service/AGC推理网关：托管边界与实测.md)——本文试验用到的那个开放问题
- [LLM Wiki](../../wiki/concepts/llm-wiki.md)
- [从线性对话到二维协作，Huabu 探索 Agent 时代的"新桌面"](https://www.microsoft.com/en-us/research/articles/huabu?lang=zh-cn)
- [Huabu User Handbook](https://microsoft.github.io/Huabu/docs/)
