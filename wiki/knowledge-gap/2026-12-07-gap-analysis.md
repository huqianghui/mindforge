---
title: 知识差距分析报告 2026-12-07
created: 2026-12-07
tags:
  - knowledge-gap
  - wiki-maintenance
stats:
  concepts: 153
  methods: 28
  decisions: 14
  claims: 1225
  maturity: 2.47
github_trending_date: 2026-12-07
arxiv_query_date: 2026-12-07
huggingface_query_date: 2026-12-07
baseline: 2026-11-23-gap-analysis
trends:
  - topic: wiki-health
    title: '新增 22 页几乎都没有学习路径，待验证 Claim 翻倍且多是只能靠实践回看的理论类'
    priority: high
    action: claim
    signals: [introspection]
    nodes: [critical-thinking, is-ought-problem, enterprise-ontology, graphrag, hybrid-linear-attention-architecture]
  - topic: model-harness-decoupling
    title: '公开榜单证明不了 harness 优势是否因模型而异，harness 进化也会过拟合基准'
    priority: high
    action: claim
    signals: [arxiv, github]
    nodes: [model-harness-codesign]
  - topic: rag-retrieval
    title: 'GraphRAG 官方仓库进入维护模式，检索框架改称上下文基础设施'
    priority: medium
    action: claim
    signals: [github]
    nodes: [graphrag]
  - topic: enterprise-ontology
    title: '本体草稿开始从 schema 和查询历史自动生成，专家只做认证'
    priority: medium
    action: claim
    signals: [github]
    nodes: [enterprise-ontology]
  - topic: local-inference
    title: 'Qwen4 把混合架构里的全注意力层换成稀疏注意力，FP4 成为默认发布精度'
    priority: medium
    action: claim
    signals: [hf]
    nodes: [hybrid-linear-attention-architecture]
  - topic: context-engineering
    title: '压缩造成的损伤集中在少数几次压缩上，先坏的是稳定性'
    priority: medium
    action: claim
    signals: [arxiv]
    nodes: [context-engineering]
  - topic: voice-agent
    title: '开源全双工语音模型能选对工具，填参数还差得远'
    priority: medium
    action: claim
    signals: [arxiv]
    nodes: [cascaded-vs-e2e-voice]
  - topic: self-evolving-agent
    title: '不需要标准答案的 harness 自改进有了开源实现，两期建议精读未落地'
    priority: medium
    action: claim
    signals: [arxiv, github]
    nodes: [recursive-self-improvement]
  - topic: agent-memory
    title: '记下一步该调哪个工具的记忆基本无效，记成文字经验更好'
    priority: medium
    action: claim
    signals: [arxiv]
    nodes: [claude-code-memory-system]
  - topic: multi-agent
    title: '最强配置也只完成三成多的多 agent 长任务，coding agent 车队工具周增最快'
    priority: medium
    action: overview
    signals: [arxiv, github]
    nodes: [agent-fleet-management]
  - topic: agent-safety
    title: '安全 harness 也能对着自适应注入去进化，自动渗透 agent 上了周榜'
    priority: low
    action: watch
    signals: [arxiv, github]
  - topic: agent-tooling
    title: '为 agent 重写的专用工具出现，按原版对照重写软件成了一类'
    priority: low
    action: watch
    signals: [github]
  - topic: industry-watch
    title: '流匹配语言模型与社区改造的循环层模型'
    priority: low
    action: watch
    signals: [hf]
---

# 知识差距分析报告（2026-12-07）

> 基线：[[2026-11-23-gap-analysis]]（14 天前）。两周里 wiki 新增 22 页（14 概念、6 方法、2 决策）、201 条 Claim，来源主要是 Agent 基础设施系列 04~15、Media Generation 系列、思考训练三篇、Ontology 与 GraphRAG 五篇，以及 11-24 的厚度补抽。覆盖、漂移、厚度三项都是 0，文章到 wiki 的编译跟上了；问题转到了另一头：**新页几乎都没有学习路径带着走，新 Claim 里六成置信度低于 0.7**。外部最值得看的是"harness 优势能不能从榜单上读出来"和两处 wiki 事实开始落后（GraphRAG 的维护状态、Qwen4 的注意力结构）。

## 一、内部知识的完备性、准确性、缺失性与引导性（维度 8）

| 角度 | 检查 | 本期（上期期末） | 一句话判断 |
|---|---|---|---|
| 完备性 | 文章有没有被编译进 wiki | 0 / 299（0 / 271） | 两周 28 篇新文全部入库 |
| 完备性 · 厚度 | 长文只抽成一两条 Claim | 0（22） | 11-24 两批补抽后清零 |
| 准确性 | Claim 是否落后于来源文章 | 0 条漂移（0） | 文章改动都已同步 |
| 准确性 | Claim 之间、与外部事实是否矛盾 | 张力 1 处，外部落后 2 处 | 张力已按官方文档裁决；GraphRAG、Qwen4 两处要补 |
| 缺失性 | 名词、层级、证据 | 52 个名词、8 页无上层（10）、250 条待验证（127） | 待验证翻倍，主要是理论类新 Claim |
| 引导性 | 页面有没有学习路径 | 84 / 195 不在路径上（63 / 173） | 新增 22 页里 21 页没有路径 |

> 上期报告写的是"验证缺口 119、引导缺口 69 / 173"，那是 11-23 早上的数。本期用同一个脚本在 11-23 期末的快照上重跑，得到 127 和 63 / 173，下面的对比都以期末数为准。

### 1. 准确性：一处张力已裁决，两处 wiki 事实落后于外部

**张力（[[aca-sandboxes]]）**：Claim 写的是"产品站标 GA，但没有可用性 SLA、不支持可用区、单区域服务"，脚本因为"GA 与 preview 说法并存"把它标成张力。今天对照官方文档核对：GA 公告（Apps on Azure 博客）确认已 GA；可靠性文档原文是 "Azure Container Apps Sandboxes doesn't offer an availability service-level agreement"，不支持可用区和区域冗余，是单区域服务。**Claim 本身完全准确**，张力来自官方 skill 与 SDK 仍标 preview，属于外部来源自身不一致。→ 不改结论，下次 `/revalidate` 时把可靠性文档补成依据。

**外部事实落后（两处，都是"补一条"而不是"改错"）**：

- [[graphrag]]（12-06 刚建页）：microsoft/graphrag 的 README 现在写明 "This project is largely in maintenance mode, and won't be accepting new PRs or implementing new features"，只修 bug 和 CVE。页面里没有这一条，读者会以为它仍在演进。同期 RAGFlow 1.0（11-06）用 Go 重写，自称 agent-native 上下文数据库。→ **补 Claim**：官方实现进入维护模式，选型时把它当参考实现而不是持续演进的框架。
- [[hybrid-linear-attention-architecture]]：摘要写"大部分层用线性注意力、少数层用全注意力保精确召回"，代表模型是 Qwen3.5（GDN : Gated Attention = 3:1）。12-03 发布的 Qwen4-35B-A3B 模型卡写的是 `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`，3:1 的比例不变，但那一层换成了稀疏注意力（预算 512 块或 2048 token）。也就是说"少数层是全注意力"已经不是所有 hybrid 模型的共同点。→ **写清适用范围**：把"全注意力"改成"全注意力或稀疏注意力"，补 Qwen4 一例；[[prefix-caching]] 里关于循环状态的论断不受影响。

### 2. 引导性：新页都在路径外，最活跃的三个领域没有入口

不在路径上的页从 63 增到 84，新增的 22 页里 21 页没有被任何路径收进去。按领域看，最活跃的三块都是整类没有路径：

- **本体与 GraphRAG**：[[enterprise-ontology]]、[[ontology-philosophy]]、[[fabric-iq]]、[[graphrag]]、方法 [[ontology-coverage-testing]]，再加 [[rag-architecture-comparison]]，6 页 75 条 Claim。LOOP_STATE「路径待更新」12-06 已登记为候选。
- **思考与认知**：[[critical-thinking]]、[[is-ought-problem]]、方法 [[six-layer-thinking-loop]]，加上沟通与表达的 [[communication]]、[[presentation]]，5 页 47 条。11-29 起登记为候选。
- **Agent 基础设施（沙箱）**：[[kata-containers]]、[[aca-sandboxes]]、[[harness-terminal-sandbox]]、决策 [[aks-vs-aca-sandbox]] 等已有 [[agent-runtime-platform]] 路径可收，只是还没刷新。

→ 动作：用 `/learning-path` **建路径**两条（本体与企业知识、思考训练），**刷新** agent-runtime-platform。

### 3. 缺失性 · 验证缺口：127 → 250，要分两类看

增加的 123 条里，69 条是两周内新抽的、置信度低于 0.7 的 Claim。按分类看，思考与认知（19）、数据本体论（13）、沟通与表达（12）三类合计 44 条，其中 [[critical-thinking]] 有 8 条、[[is-ought-problem]] 有 5 条停在 0.5。这些都是方法论与理论类论断，**做实验改不了它们的置信度**，能改的是实践记录：deep-thinking 的到期回看（12-18、2027-01-03 两篇）跑完后，按"这一步在真实问题里是否起作用"回写。

技术类里能用一次实验改结论的，仍是上期那几项，加一项本期新的：

| 实验 | 改哪条 | 当前 → 预期 |
|---|---|---|
| 同一模型在两个 harness 上各跑同一批任务，四格都在 30 天内、版本一致 | [[model-harness-codesign]] 的"harness 当受控变量" | 补适用条件（见第四节） |
| 在 calc_x 上用同一 reward 对比 agent-lightning 与 rllm 收敛 | [[rl-infra-framework-selection]] 收敛稳定性 | 0.3 → 0.7 |
| 常驻入口加会话执行池的最小原型 | [[resident-vs-session-agent-runtime]] 两种形态会合 | 0.55 → 0.75 |

### 4. 缺失性 · 层级与名词缺口

**层级缺口 10 → 8 页**，剩下的 [[terminal-multiplexer-for-ai]]、[[notion-as-ai-layer]]、[[global-workspace-llm]] 仍是散点；[[distributed-training-parallelism]]、[[global-secure-access]] 沿用上期判断——缺的是训练基础设施、企业网络访问这两层伞形页，页面没多起来之前不建。

**名词缺口 48 → 52 个**，新出现的 `cosmos`、`grpo`、`lora`、`sft`、`rollout`、`jepa`、`tts`、`ice`、`openfga`、`dlp` 等，逐个看都是两类：已经是某页的别名或 Claim 主体（如 `sft` 在 [[agent-lightning]]、`jepa` 在 [[world-model]]、`ice` 在 WebRTC 相关页），或是产品名、泛词（`cosmos`、`dlp`、`sharepoint`）。没有真缺页。`openfga`（3 篇）在 [[relationship-based-access-control]] 里已有专门 Claim，按惯例作证据。

### 5. 答不上的问题

本期最活跃的两个领域，各问三个"为什么 / 什么时候不该"：

**本体与 GraphRAG**

1. 本体先行时为什么不必先建完整本体？——[[graphrag]] 有"从要回答的那批问题倒推子领域"。**能答**。
2. 什么时候根本不需要本体、直接 SQL 就够？——wiki 里没有。**答不上**。外部有一个现成答案：NVIDIA auto-ontology 的 README 写"一个建模良好的数据源、问题固定时，直接 SQL 可能就够"，本体在"问题开放、数据源多且定义冲突、要跨团队复用、上下文装不下全部文档"时才值得。
3. 本体的定义层能不能自动起草？——[[enterprise-ontology]] 说实例层大多自动产生、定义层靠专家评审，但没有"定义层也能先自动起草再认证"这条路。**部分能答**。

**思考与认知**

1. 为什么"解释一件事为什么发生"容易被当成"它合理"？——[[is-ought-problem]] 有。**能答**。
2. 什么时候不该走完整的六层？——[[six-layer-thinking-loop]] 只有"时间只有几分钟用快速模式"，没有"哪类问题不值得深想"。**部分能答**。
3. 判断的置信度怎么校准、回看后怎么改？——wiki 里没有。**答不上**；deep-thinking skill 有"校准预测"练习，但没有编译进 wiki。

→ 动作：本体组第 2、3 题对应第四节趋势 4，补进 [[enterprise-ontology]]；思考组第 3 题等 12-18 第一篇回看后，用真实回看记录写，不凭 skill 文档直接写。

### 上期建议的落实情况

上期 7 条建议，当天落实了 5 条（复核两条出处、系列 14 入库、建具身智能路径、外部 6 条 Claim、Azure 配额外链），读书笔记 11-24 改为入库。没动的仍是两项：

- **三项实验**（Substrate、两跳网关、agent-lightning 对照）：需要 AKS 与 GPU 环境；
- **τ-Voice 原文**：仍在追踪任务里。

另外，[[2026-10-19-gap-analysis]] 建议精读的 NemotronLabs VoiceChat、[[2026-10-25-gap-analysis]] 建议精读的 Harness²，两期过去都没有进 wiki。本期读了全文（见第四节），作为外部补 Claim 的一部分处理。

## 二、内省总览（维度 1-3）

**规模**：153 概念 / 28 方法 / 14 决策，1225 条 Claim（上期 139 / 22 / 12，1024 条）；active 1187、stale 36、outdated 2。

### 覆盖广度（维度 1）

**新增 22 页、删除 0 页**：概念 [[aca-sandboxes]]、[[agent-fleet-management]]、[[agent-registry]]、[[ai-writing-fingerprint]]、[[communication]]、[[critical-thinking]]、[[fabric-iq]]、[[graphrag]]、[[harness-terminal-sandbox]]、[[is-ought-problem]]、[[kata-containers]]、[[presentation]]、[[video-generation-model]]、[[workload-identity]]；方法 [[agent-in-sandbox-remote-control]]、[[ontology-coverage-testing]]、[[presentation-preparation]]、[[regulation-first-design]]、[[six-layer-thinking-loop]]、[[video-model-test-plan]]；决策 [[aks-vs-aca-sandbox]]、[[video-production-route-selection]]。

| 分类 | 页 | Claims | Claim/页 | 链到方法 | 单来源 | 低置信 | 成熟度 |
|---|---|---|---|---|---|---|---|
| AI Agent 理论与架构 | 57 | 422 | 7.4 | 7 | 12 | 6 | 2.57 |
| LLM 推理与训练 | 17 | 119 | 7.0 | 4 | 4 | 1 | 2.48 |
| 语音与实时交互 | 15 | 119 | 7.9 | 2 | 2 | 0 | 2.51 |
| Azure 与云平台 | 9 | 83 | 9.2 | 1 | 0 | 4 | 2.57 |
| 知识管理与工具 | 11 | 70 | 6.4 | 1 | 1 | 6 | 2.41 |
| 数据本体论 | 3 | 40 | 13.3 | 2 | 0 | 2 | 2.64 |
| 具身智能 | 6 | 38 | 6.3 | 0 | 0 | 0 | 2.29 |
| 工程质量与测试 | 6 | 21 | 3.5 | **0** | 4 | 4 | **1.72** |
| 思考与认知 | 2 | 19 | 9.5 | 2 | 0 | **13** | 2.67 |

（决策页 14 页不在 index 的领域分类下，单独一组，成熟度 2.39；方法页按方法类型分组，表中略。）

- **只有概念没有方法的领域**：工程质量与测试、具身智能、Vibe Coding（0 页链到方法），与上期相同；Claude Code 与扩展生态本期有 1 页链到方法。
- **AI Agent 理论与架构** 57 页只有 7 页链到方法（12%），比上期的 18% 更低——新进来的沙箱类页面多是机制描述。

**暗引用**：只剩 1 处，`[[2026-04-27-周日]]`（[[voice-activity-detection]] 来源区）。LOOP_STATE 已连续 14 轮记为"该日日记不存在"，核对后发现**日记其实存在**，只是 04-27 是周一，链接把周几写错了（论文笔记也是 04-27）。→ 已改为 `[[2026-04-27-周一]]`，死链清零。

### 认知深度（维度 2）

- **低置信度 Claim（≤ 0.5，active）46 条**（上期 19），其中 23 条是两周内新抽的；[[critical-thinking]] 8 条、[[is-ought-problem]] 5 条最集中，其余是 [[graphrag]]、[[six-layer-thinking-loop]]、[[skill-hub-ecosystem]]、[[testcontainers]]、[[llm-wiki]]、[[three-layer-token-optimization]] 各 2 条；
- **单来源页 39 个**（37），AI Agent 理论与架构 12 个，工程质量与测试 6 页里仍有 4 页单来源；
- **孤立页 2 个**：[[terminal-multiplexer-for-ai]]、[[intelligent-dictation]]，与上期相同。

### 知识成熟度（维度 3）

按 Claim 数加权的平均成熟度 **2.47 / 3.0（🌳 成熟）**，上期 2.40。分布：精通 96、成熟 68、成长 31、萌芽 0。

- 计算脚本这期固定为 `wiki/scripts/gap-stats.py`，以后各期用同一口径对比（上期是临时脚本，没有留下）。"实践验证"按 Claim 或来源里是否出现实测、实践、实战、实跑、实验、真机等词判断，是近似口径。
- 最成熟的大类是 AI Agent 理论与架构和 Azure 与云平台（都是 2.57）；思考与认知 2.67、数据本体论 2.64 分数高，但只有两三页，主要来自 Claim 多、关联密，不代表验证充分（低置信 Claim 正是这两类最多）。
- 最薄弱的仍是工程质量与测试（1.72）和分层策略方法组（1.69），也是整类没有学习路径的地方。

## 三、GitHub 趋势对标（维度 4）

信号 A（90 天、30 天新锐各 30 个）与信号 C（15 个关键词 × 半年新锐 / 近 7 天活跃）共 227 个仓库，按 velocity 排序，剔除模拟器、系统工具、下载器等与你的领域无关的：

| 趋势主题 | 代表仓库 | Stars | Velocity | 创建 | 信号 | wiki | 建议 |
|---|---|---|---|---|---|---|---|
| 为 agent 重写的专用工具 | wrong-nebula/forma（纯 Rust 无头建模，替代 Blender bpy，带 MCP） | 12.0k | 2397 | 12-02 | A C | ❌ | 观望 |
| 按原版对照重写软件 | storytold/craft-anything、erkamyaman/rust-anything、EL4CTEO/fast-anything | 49.8k / 14.8k / 6.9k | 1346 / 705 / 431 | 10-31 / 11-16 / 11-21 | A C | ❌ | 观望 |
| DeepSeek Harness 生态 | dsh-our-free-model、dsh-Go、deepseek-ai/dsh-superagent-prototype | 95.5k / 39.9k / 25.3k | 1291 / 928 / 683 | 09-24 / 10-25 / 10-31 | A C | 🔶 | 补充 |
| 让 coding agent 少写代码 | DietrichGebert/ponytail | 206k | 1159 | 06-12 | C | ❌ | 观望 |
| 设计品味类 skill | heydamir/unslop | 27.1k | 696 | 10-29 | A C | ❌ | 观望 |
| 一个入口切换各家订阅 | yetone/magpie | 46.5k | 620 | 09-23 | A C | 🔶 | 无 |
| coding agent 车队 | stablyai/orca | 162k | 611 | 03-17 | B C | 🔶 | 补充 |
| 自动渗透测试 agent | BaaRai/ARTEX | 33.7k | 563 | 10-08 | A C | ❌ | 观望 |
| 非自回归判断模型 | NandhaKishorM/laya | 36.2k | 453 | 09-18 | A | ❌ | 观望 |
| 递归 harness 优化 | google-research/harness2 | 27.4k | 441 | 10-06 | A | 🔶 | 补 Claim |
| 团队共用的 agent harness | yc-software/qm | 16.5k | 126 | 07-29 | B | ❌ | 观望 |
| 本体自动起草 | NVIDIA/auto-ontology | 19.5k | 87 | 04-27 | B | 🔶 | 补 Claim |
| 云上沙箱 | TencentCloud/CubeSandbox | 13.6k | 56 | 04-10 | C | 🔶 | 无 |

两个值得展开的：

- **dsh-superagent-prototype** 是 DeepSeek 官方放出的研究原型：一个常驻在 GitHub 仓库上、监听 issue 和飞书消息的主动式 coding agent，设计原则写的是"占用尽量少的人的注意力"，文档按哲学、领域模型、授权、执行、提示、面板、部署、架构八篇排。和 [[hermes-agent]]、常驻 agent 方向同一类，可以作为 dsh 生态 Claim 的补充证据。
- **Forma** 的 README 自报：12 个模型、9 个实验里通过率从 bpy 的 79.1% 到 95.5%~100%，completion token 少 3.49 倍。这和 Blender 系列里"官方 MCP 加 bpy 脚本"是同一个场景的另一种答案——不让 agent 写通用脚本，而是给它一门为 agent 设计的声明式语言。数字是项目自测，未核实。

**周榜与月榜（信号 B）**：OSSInsight 在 12-04 停止服务（其事件数据自 3 月起只剩约 0.3%），本期改用 Trendshift、Starpace、GitStock 周快照和 githubtrends 的 11 月汇总：

- **11-30 ~ 12-06 周增量**：stablyai/orca +14,537（连续两期第一）、ARTEX +9.1k（Starpace AI agents 榜，12-03）、mattpocock/skills +5,937、obra/superpowers +5,922、firecrawl +5,254、ponytail +4,819、Hallmark（设计 skill）+4,720、last30days-skill +4,484；GitStock 12-03 周快照里 stitch-skills +2,668、ffmpeg-skill +2,675、AG-UI +808。
- **11 月汇总**：涨得最多的是 NVIDIA/auto-ontology（覆盖后 +2,978）。

**分领域检索（信号 B）**：

- **AI Agent**：周榜被"车队"（orca）、"安全"（ARTEX、Decepticon 这类自动红队）和 skill 包占满；一篇聚合文提到 CISA 11-30 对这类工具发了警告，只有单一来源，**未核实，不采用**。
- **Voice AI**：没有新的高增长仓库。领域内值得记的是 qwen-audio-agent（实时语音 runtime，3.3k）、sophon-realtime（开源全双工、能听语气）；架构层面的新东西在 arXiv（见第四节）。
- **MCP 与 Claude 生态**：skill 继续是周榜主体（stitch-skills、ffmpeg-skill、Claude-BugHunter）；Chrome DevTools MCP、AG-UI 稳定增长。
- **LLM 推理**：本地推理引擎一批（Strata、Magnitude 把模型分摊到 GPU、内存和 SSD；Mirai 的 DFlash 投机解码自称比 llama.cpp 快 4 倍，来源是一条社交帖，**未核实**）；trnrt 给出 Trainium 上的开源推理引擎。和 [[llm-serving]] 相关，暂无要改的结论。
- **Vibe Coding**：Spec Kit 15 万星，一篇专栏用它当"规格驱动开发仍在扩散"的信号；HKUDS/Vibe-Trading 的新版把会话做成可回放的 `thread.jsonl`。
- **RAG**（已降级，只看反转信号）：RAGFlow 1.0 用 Go 重写并改称上下文基础设施，microsoft/graphrag 进入维护模式，增长集中在 Graphify（代码库转知识图谱）和 claude-mem 这类记忆工具。**没有反转信号，维持降级**，但第 1 节的 GraphRAG 状态要补。

几点判断：

- **orca 连续两期周增第一**，"用自己的订阅同时调度多个 coding agent"已经是 [[agent-fleet-management]] 在个人侧的主流形态，可以在该页补一条个人侧的现状。
- **"重写"成了一类 agent 用法**：craft-anything、rust-anything、fast-anything 都是"对着原版逐步重写、每一步和原版比对"，和"给 agent 一个可对照的验收标准"是同一个思路。
- 上期的"skill 从工具封装扩展到审美和判断"仍成立：unslop、Hallmark 都是设计品味类。

## 四、arXiv 前沿对标（维度 5）

6 个领域各检索一次（`include_domains=arxiv.org`、近一个月）。要据以补 Claim 的 9 篇都用 `tavily_extract` 打开了全文或 HTML 版核对：

| 论文 | 时间 | 核心贡献 | wiki | 相关性 | 建议 |
|---|---|---|---|---|---|
| Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific?（2612.00693） | 12 月 | 要判断"某个 harness 对 A 模型比对 B 模型更有帮助"，需要两模型 × 两 harness 四格可比的数据。审计两个榜单：Terminal-Bench 2.0 前 20 的 17 个单模型条目里 9 个凑得齐四格，SWE-bench Verified 13 个里 8 个，但**没有一个四格在 30 天内提交且 harness 版本一致**；最新的 6 个 Terminal-Bench 条目一个四格都没有 | 🔶 | 高 | 补 Claim |
| TransHarness（2611.33757） | 11 月 | harness 进化在源基准上有效，换到 DeepSWE v1.1 就掉分（Meta-Harness 一例）；HarnessOpt-Bench 里进化后的简单 harness 仍落后成熟的 OpenCode。强模型上要有净收益，回归率与修复率之比必须足够低 | 🔶 | 高 | 补 Claim |
| Harness²（2610.14224） | 10 月 | 不动权重、不需要标准答案：任务内用"提议—探测—组合"对比几种改法的行为差异来改 harness，任务间把有证据的经验沉淀成"改进 harness"。GLM-5、Gemini 3.5 Flash 单步提升最多 11.5 分（WorkBuddy-Bench）、4.5 分（JobBench）、11.8 个百分点（LAB）。实验表只读到摘要与引言层面，数字以摘要为准 | 🔶 | 高 | 补 Claim |
| Adapting Context Compression with Counterfactual Continuations / PAIR（2609.36526） | 9 月 | 从同一个 agent 状态出发，分别带压缩和不带压缩继续跑，发现**压缩先损害稳定性（多次都对），后损害能不能做对**，而且严重退化集中在少数几次压缩上，不是均匀累积；据此只改压缩模板里出问题的部分，Pass^3 在所有基准上优于 ACON | 🔶 | 高 | 补 Claim |
| Rethinking Tool Graph Memory（2610.21571） | 10 月 | 9 个模型、2 个基准：记"下一步调哪个工具"的工具图记忆很少显著优于基线，有收益时 LLM 调用多一倍以上；随机给建议也能保留大部分收益，说明收益来自多算了一轮，不是记忆本身。同样的经验写成文字型"情境经验"更好，几乎不加调用。实验以中小开源模型为主（Mistral-Small-24B、gpt-oss-20b 等） | ❌ | 中 | 补 Claim |
| NemotronLabs VoiceChat（2609.21967） | 9 月 v2 | 第一个完全开源、带工具调用的全双工 speech-to-speech 模型。FDB 3.0 上选工具 F1 82.5%，高于 Gemini Live 2.5 / 3.1，但参数准确率 42.2%、Pass@1 33.0%，都低于两者 | 🔶 | 高 | 补 Claim |
| Realtime-Venus（2609.13814） | 9 月 v3 | 前台对话模型和后台执行 harness 分开跑：要调工具时前台发出一段不显示、不念出来的委托，后台异步执行，结果按新鲜度和播放状态在合适的位置插回对话，前台不用结束当前这一轮 | ❌ | 中 | 补 Claim |
| WorkflowArena（2611.12856） | 11 月 | 上期只读了摘要，本期补读全文：145 个长任务、8 个领域、25 个配置，最强的 Claude Opus 5.5 + Claude Code max effort 平均也只完全完成 36.95%，没有哪个配置在所有领域领先；固定执行者后，工作流组织本身就有独立影响 | 🔶 | 中 | 了解 |
| Evolution Under Fire（2611.22583） | 11 月 | 在自适应注入压力下进化安全 harness，任务模型不动。有压力反馈时，效用达标的候选里最好的攻击成功率是 17/560，没有反馈是 146/560；进化出的 harness 能迁移到别的任务模型 | ❌ | 中 | 观望 |
| PSE（2611.36134） | 11 月 | 把工具使用拆成规划、选择、执行，逐个换成弱模型，规划掉得最多（仅摘要） | ❌ | 中 | 观望 |
| Code as Orchestration（2612.03504） | 12 月 | 把多 agent 编排写成可执行脚本，失败后诊断并重写脚本（仅摘要） | ❌ | 中 | 观望 |
| SoK: Security Benchmarking for Autonomous AI Agents（2612.06948） | 12 月 | 综述：指令遵循越强，对间接注入越脆弱；建议用信息流和越权指标替代二元攻击成功（综述，仅摘要） | ❌ | 低 | 观望 |

**harness 这一组**最值得补。上期 [[model-harness-codesign]] 刚补了"评测开始把 harness 当受控变量"，本期两篇给出了它的边界：一是**公开榜单本身证明不了"harness 优势因模型而异"**，要自己补齐四格对照；二是**harness 进化会对源基准过拟合**，在成熟 harness 上还可能净回归。加上 Harness² 给的"不需要标准答案"的改法，三篇合起来正好回答"harness 能不能自动改、改了能不能信"。

**上下文压缩**接着上期的结论：上期说"损失取决于任务状态存在哪里"，PAIR 补上"损失集中在哪几次压缩"——排查时不必怀疑每一次压缩，找出那几个边界即可。这条可以作为 [[context-engineering]] 压缩 Claim 的第二个适用条件。

**语音两篇**回应了 [[cascaded-vs-e2e-voice]] 的老假设"端到端不能调工具"：开源端到端已经能调，但参数抽取仍明显弱于选工具；Venus 的前后台双循环和上期立场文章"单设一层决策"是同一个方向，而且给出了具体的插回机制。

## 五、HuggingFace 模型近期动向（维度 6）

likes 前 1000、trendingScore 前 300、downloads 前 100 合并去重，近 60 天创建的 236 个、近 90 天 286 个，按 likes/天排序（衍生的 GGUF、去审查版合并到原模型下说明）：

| # | 模型 | Velocity | 创建 | 要点 | 重要性 |
|---|---|---|---|---|---|
| 1 | Qwen/Qwen4-35B-A3B | 1526 | 12-03 | 35B 总参 / 3B 激活，外加 20B n-gram 嵌入；40 层按 3 层 Gated DeltaNet + 1 层稀疏注意力排，原生 1M 上下文；Apache 2.0。unsloth 的 GGUF 4 天下载 1125 万 | 🔴 |
| 2 | thinkingmachines/Inkling-2-Mini | 224 | 11-17 | 上期第一；HF 秋季报告称它是西方模型在 Hub 上最快的首发（13 天 6921 likes） | 🟡 |
| 3 | baidu/Unlimited-SVG | 217 | 11-25 | 把任意图片重画成可编辑 SVG，激活 0.5B，能持续生成上万 token 的 SVG | 🟡 |
| 4 | Amazon-FMR/Ergo | 185 | 11-23 | 1.1T 总参 / 55B 激活，主 checkpoint 是 MXFP4（626 GB），1M 上下文；模型卡自报 DeepSWE 74.2%、Terminal-Bench 4.0 46.2% | 🔴 |
| 5 | XingChen-AGI/Xing4.1-Preview | 111 | 11-25 | 同时发 NVFP4 版 | 🟢 |
| 6 | deepseek-ai/DeepSeek-V4.1-Flash-1017 | 107 | 10-17 | 上期已报 | 🟡 |
| 7 | prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 106 | 11-24 | 三值权重，下载 116 万 | 🟡 |
| 8 | LumineResearch/Lumine2 | 105 | 12-02 | 带论文的多模态模型 | 🟢 |
| 9 | black-forest-labs/flung-8b | 103 | 12-04 | BFL 第一个语言模型：流匹配，一次起草 128 个 token 并行去噪，每次前向平均 4.8~6.5 个 token；仅限非商业研究 | 🟢 |
| 10 | google/medgemma-2-26B-A4B-it | 86 | 12-01 | 医疗多模态 MoE | 🟢 |

### 领域模型扫描（信号 E）

5 个 pipeline_tag 加 9 个关键词，likes、downloads 两种排序各取 60 个，后过滤近 90 天：

| 领域 | 近 90 天头部 | L/D | 说明 |
|---|---|---|---|
| LLM | Amazon Ergo、Ternary-Bonsai-2.5-27B | 0.11、0.001 | 前者关注远大于使用，后者已在本地大量使用 |
| ASR | ai-sage/GigaAM-v4、NVIDIA Nemotron-3.5-Transcribe-30B-A4B | 0.015、0.020 | 新出现的只有 GigaAM-v4 |
| TTS | fishaudio drama-3、Zyphra ZONOS3-Mini | 0.014、0.002 | 与上期相同，无新头部 |
| 多模态 | Qwen4-35B-A3B、Inkling-2-Mini | 0.06、0.013 | 新基座都是多模态 |
| any-to-any | LiquidAI LFM3-Omni-2B、medgemma-2-E4B | 0.02、0.08 | 小尺寸全模态 |
| 代码 | 只有社区 3D 代码微调 | — | 代码类仍没有大模型新发布 |
| 函数调用 | 近 90 天 8 个，最高 0 likes | — | 与上期结论一致：工具调用是基座能力 |
| 循环层 | `Looped-Qwen4-35B-A3B`、`Looped-Qwen3.8-27B` 等 89 个 | — | 社区开始把现成模型改造成循环层（引 arXiv 2610.02185），下载接近 0 |

### 技术方法动态（信号 F）

5 次 Tavily 检索（HF 博客微调、蒸馏与量化、热门模型、PEFT、量化格式）的要点：

- **量化**：Qwen4 发布当周就有 NVFP4、FP8、GGUF、GSQ-RCO（按每个张量的敏感度分配位宽的 2~3.5 bit GGUF）和 Mirai 的 Apple silicon 版本；Ergo 主发布就是 MXFP4。一篇格式对比文指出 NVFP4 每值约 4.5 bit，文件大小和 4 bit GGUF 差不多，**省的是算力不是显存**。
- **量化后的 agent**：SteerDistill（2611.13410）用全精度教师在闭环里纠正量化学生的失败回合，再蒸进学生；2611.22128 指出量化模型沿用全精度的采样参数会留下可恢复的误差（均仅摘要）。
- **微调**：HF 秋季报告：高下载模型的衍生品里最多的仍是微调与 LoRA 适配器；LoRA 侧没有新方法，PEFT 文档里的 LoRA+ 是被反复引用的小改进。
- **架构**：Qwen4 的线性 + 稀疏混合、Ergo 的 256 专家 MoE、FLUNG 的流匹配语言模型、社区的循环层改造——本期新出现的是"把全注意力层也换成稀疏"和"非自回归语言模型"两条。

值得关注的新趋势，按重要性：

1. **Qwen4 把混合架构推到线性 + 稀疏**（🔴）：直接影响 [[hybrid-linear-attention-architecture]] 的摘要表述（见第一节）。
2. **FP4 成为大模型的默认发布精度**（🟡）：上期是 Inkling 系列，本期 Ergo 万亿参数也以 MXFP4 为主 checkpoint。
3. **非自回归语言模型出现可用的 8B**（🟢）：FLUNG 是研究产物、非商用，先观望。

## 六、近期趋势综合（维度 7，按重要性）

1. 🔴 **内部：新页没有入口、理论类 Claim 待回看**（内省）：22 页新页 21 页不在路径上；新增的低置信 Claim 一半是思考与本体类理论论断，要靠实践回看而不是实验。→ 建两条路径，回看后回写置信度。
2. 🔴 **harness 优势要自己对照、进化会过拟合**（arXiv + GitHub）：公开榜单凑不齐四格对照，harness 进化在新基准上会掉分，Harness² 提供不需要标准答案的改法。→ [[model-harness-codesign]] 补适用条件，[[recursive-self-improvement]] 补 Harness² 一条。
3. 🟡 **GraphRAG 官方实现进入维护模式**（GitHub）→ [[graphrag]] 补一条。
4. 🟡 **本体草稿自动生成、专家认证**（GitHub）：NVIDIA auto-ontology 从 schema、元数据、查询历史起草本体，用"有本体和没本体时 agent 答案的提升"来评价，并写明什么时候直接 SQL 就够。→ [[enterprise-ontology]] 补一条，同时回答第一节的两个答不上的问题。
5. 🟡 **Qwen4 线性 + 稀疏、FP4 默认发布**（HF）→ [[hybrid-linear-attention-architecture]] 写清适用范围。
6. 🟡 **压缩损伤集中在少数边界**（arXiv）→ [[context-engineering]] 补一条。
7. 🟡 **开源全双工能调工具、参数仍弱；前后台双循环**（arXiv）→ [[cascaded-vs-e2e-voice]] 补一条。
8. 🟡 **工具图记忆无效、文字经验更好**（arXiv）→ 补进 [[claude-code-memory-system]] 或记忆相关页，注明实验以中小开源模型为主。
9. 🟡 **多 agent 长任务最强也只完成 36.95%、coding agent 车队周增第一**（arXiv + GitHub）→ 了解概况，可在 [[agent-fleet-management]] 记一条个人侧现状。
10. 🟢 自适应注入下进化安全 harness、自动渗透 agent 上周榜（arXiv + GitHub）；为 agent 重写的专用工具（GitHub）；流匹配语言模型与循环层改造（HF）：观望。

## 七、学习建议

先内部、后外部：

1. **准确性**：[[graphrag]] 补"官方仓库维护模式"；[[hybrid-linear-attention-architecture]] 把"少数层全注意力"写清适用范围、补 Qwen4；[[aca-sandboxes]] 张力维持原结论，下次复核补可靠性文档作依据。
2. **引导性**：`/learning-path` 新建"本体与企业知识""思考训练"两条，刷新 agent-runtime-platform（LOOP_STATE「路径待更新」里已有对应条目）。
3. **缺失性 · 验证**：思考类 13 条低置信 Claim 等 12-18、2027-01-03 两次深度思考回看后回写；技术实验仍是上期三项，本期加一项"四格对照"。
4. **缺失性 · 答不上的问题**：本体组两题用 auto-ontology 的材料补进 [[enterprise-ontology]]（第 2 题"什么时候直接 SQL 就够"写成适用范围）。
5. **外部补 Claim**（9 篇已读全文，Harness² 数字以摘要为准）：harness 三篇 → [[model-harness-codesign]]、[[recursive-self-improvement]]；PAIR → [[context-engineering]]；VoiceChat、Venus → [[cascaded-vs-e2e-voice]]；工具图记忆 → 记忆页。这也补上了 10-19、10-25 两期建议精读却没落地的两篇。

### 当天已处理

- **暗引用**：[[voice-activity-detection]] 的 `[[2026-04-27-周日]]` 改为 `[[2026-04-27-周一]]`（日记存在，原链接周几写错），死链 1 → 0。
- **统计脚本**：维度 1~3 的计算固定为 `wiki/scripts/gap-stats.py`。
- **topics.yml**：新增 `enterprise-ontology`（企业本体与语义层，line pkc）。

## 附：采集执行记录

- **内省**：`structural-gaps.py` 八节输出；同一脚本在 11-23 期末快照（`git archive 8d401c9`）上重跑得到对比基线（验证 127、引导 63 / 173、厚度 22）；`gap-stats.py` 计算分类、成熟度、暗引用；新增页用 `git diff --name-status` 对照上期报告提交。
- **GitHub 信号 A、C**：gh api 90 天、30 天新锐各 30 个，15 个关键词 × 半年新锐 / 近 7 天活跃各 10 个，合并 227 个仓库，按 trend_score 与 velocity 排序；对 forma、craft-anything、harness2、laya、dsh-superagent-prototype、auto-ontology 读了 README。
- **GitHub 信号 B**：GitHub Trending 周、月检索各一次，加 AI Agent、Voice AI、MCP 与 Claude、LLM 推理、Vibe Coding、RAG 六个领域各一次。**`ossinsight OR star-history` 那一路失败**：OSSInsight 已于 12-04 停止服务，其趋势页显示自 3 月起事件数据不完整、榜单为空；改用 Trendshift 首页、Starpace AI agents / RAG 周榜、GitStock 12-03 周快照、githubtrends 11 月 CSV 与两份 11-30 ~ 12-06 周榜汇总，并对其中 8 个仓库用 gh api 核对星数与创建时间。
- **microsoft 组织仓库**：gh api 因组织 SAML 强制返回 403，改用 tavily_extract 读 GitHub 页面核对 GraphRAG README 原文。
- **arXiv**：Tavily `include_domains=arxiv.org` + `time_range=month`，6 个领域各 1 次。表中"补 Claim / 了解"的 9 篇用 tavily_extract 打开全文或 HTML 版核对结论与数字；Harness² 的 HTML 版只取到摘要与引言，实验表未读到，表中已注明数字以摘要为准；PSE、Code as Orchestration、SoK 只读摘要，标"仅摘要"，建议只到观望。
- **HuggingFace 信号 D**：API 按 likes（1000）、trendingScore（300）、downloads（100）排序，合并后过滤近 60 / 90 天；Qwen4、Ergo、FLUNG、Unlimited-SVG 读了模型卡原文，Qwen4 的层排布与 Ergo 的参数、精度都来自模型卡。
- **HuggingFace 信号 E**：5 个 pipeline_tag + 9 个关键词（含本期新增的 nvfp4、looped），likes、downloads 各 60 个，后过滤近 90 天。
- **HuggingFace 信号 F**：5 次 Tavily 检索，均有结果。
- **外部事实核对**：ACA Sandboxes 的 GA、SLA、可用区对照 GA 公告与 Microsoft Learn 可靠性文档原文。

### 交付前自检

| 步骤 | 状态 |
|---|---|
| 1 获取日期 | 已做 |
| 2 wiki 现状与上期基线 | 已做（另用期末快照重跑脚本校正基线） |
| 3 GitHub 信号 A | 已做 |
| 3 GitHub 信号 B | 已做；OSSInsight 失败已说明并换源 |
| 3 GitHub 信号 C 与 trend_score | 已做 |
| 3 arXiv 6 领域与全文核对 | 已做；Harness² 实验表未取到已说明 |
| 3 HF 信号 D、E、F | 已做 |
| 4 维度 1（含暗引用、与上期对比） | 已做 |
| 4 维度 2、3 | 已做 |
| 4 维度 4~7 | 已做 |
| 4 维度 8（八节判读、答不上的问题） | 已做 |
| 5 报告与 trends、topics.yml、校验脚本 | 已做（见校验结果） |
| 6 更新日记 | 已做 |
