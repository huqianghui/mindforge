---
title: 知识差距分析报告 2026-12-23
created: 2026-12-23
tags:
  - knowledge-gap
  - wiki-maintenance
stats:
  concepts: 164
  methods: 28
  decisions: 14
  claims: 1316
  maturity: 2.26
github_trending_date: 2026-12-23
arxiv_query_date: 2026-12-23
huggingface_query_date: 2026-12-23
baseline: 2026-12-07-gap-analysis
trends:
  - topic: wiki-health
    title: '迁移后的待验证 Claim 九成六只有推断，17 篇新文没进 wiki，上期两条路径仍未建'
    priority: high
    action: claim
    signals: [introspection]
    nodes: [personal-knowledge-compiler, claim-based-schema, enterprise-ontology, critical-thinking]
  - topic: wiki-health
    title: '决策节点没有归属概念，今天的边审查又让 17 个节点失去上层'
    priority: medium
    action: claim
    signals: [introspection]
    nodes: [rl-infra-framework-selection, voice-agent-build-approach, prompt-optimization-tool-selection, owl]
  - topic: model-harness-decoupling
    title: '换 harness 安全评测结论也跟着变，同一模型最多差 46 个百分点'
    priority: high
    action: claim
    signals: [arxiv]
    nodes: [agent-harness, model-harness-codesign]
  - topic: context-engineering
    title: '压缩后只留下 6% 精确细节，带着摘要的 agent 反而少回查原始记录'
    priority: high
    action: claim
    signals: [arxiv, github]
    nodes: [context-engineering]
  - topic: computer-use
    title: 'Skydive 发布一周，开源的语音加屏幕桌面 agent 成为周榜第一'
    priority: medium
    action: overview
    signals: [github]
    nodes: [computer-use]
  - topic: voice-agent
    title: '开源全双工语音模型 12 月集中发布，说话和调工具开始拆成两路并行'
    priority: medium
    action: claim
    signals: [arxiv, hf, github]
    nodes: [turn-taking, cascaded-vs-e2e-voice]
  - topic: agent-authorization
    title: '工具调用的授权下沉到推理服务层，用读入不可信数据之前的状态复核目标'
    priority: medium
    action: claim
    signals: [arxiv]
    nodes: [relationship-based-access-control]
  - topic: multi-agent
    title: '多加 agent 会放大大家都知道的事，只有一个 agent 知道的事被淹没'
    priority: medium
    action: claim
    signals: [arxiv]
    nodes: [orchestrator-pattern-multi-agent]
  - topic: local-inference
    title: 'NVFP4 加 MXFP8 混合精度和量化感知蒸馏成为开源模型的发布方式'
    priority: medium
    action: overview
    signals: [hf]
    nodes: [hybrid-linear-attention-architecture]
  - topic: agent-tooling
    title: 'Skills 合集继续霸榜，三个仓库都在三十万星以上'
    priority: low
    action: watch
    signals: [github]
    nodes: [skill-hub-ecosystem]
  - topic: agent-memory
    title: '记忆层仓库单日涨两千星，记忆是 agent 栈里争夺最激烈的一层'
    priority: low
    action: watch
    signals: [github]
    nodes: [agent-memory-lifecycle]
  - topic: agent-safety
    title: '自主渗透测试 agent 连续两周拿下周榜第一'
    priority: low
    action: watch
    signals: [github]
  - topic: agent-eval
    title: 'Anthropic 开源验证优先的编程语言 Rattle，只是研究预览'
    priority: low
    action: watch
    signals: [github]
---

# 知识差距分析报告（2026-12-23）

> 基线：[[2026-12-07-gap-analysis]]（16 天前）。这期和上期之间最大的事不在内容上：12-23 当天 Claim 全库迁移到"证据项 + 脚本算等级"，关系类型加了第十种 is-a，182 条组成 / 扩展边重新裁决。所以本期多个指标的口径变了，**成熟度 2.47 → 2.26、验证缺口 250 → 624、stale 36 → 188 都主要是换尺子，不是知识变差**，下文逐项说明。按新尺子看，最该处理的是三件事：17 篇新文章没进 wiki（EKC 系列、两组流式视频论文、Voice Live 18/19、Computer Use 11/12）；上期建议里四条外部 Claim 和两条学习路径没有落地；待验证 Claim 几乎全是"只有推断"的理论类，做实验改不了，只能靠人工审定或实践回看。

## 一、内部知识的完备性、准确性、缺失性与引导性（维度 8）

| 角度 | 检查 | 本期（上期） | 一句话判断 |
|---|---|---|---|
| 完备性 | 文章有没有被编译进 wiki | 17 / 332（0 / 299） | 12-19 之后的新文全部积压，其中 EKC 五篇与 Computer Use 11/12 还没进待提取队列 |
| 完备性 · 厚度 | 长文只抽成一两条 Claim | 2（0） | Vibe Coding 08、09 各 2 条，需逐篇判断 |
| 准确性 | Claim 是否落后于来源文章 | 0 条漂移（0） | 迁移时逐条对过来源，没有落后 |
| 准确性 | Claim 之间、与外部事实是否矛盾 | 张力 1 处，外部落后 0 处 | 张力仍是 ACA Sandboxes，上期已裁决；Skydive 等新发布 wiki 已同步 |
| 缺失性 | 名词、层级、证据 | 68 个名词（52）、25 页无上层（8）、624 条待验证（250） | 层级缺口主要是今天退役边的副作用；待验证是口径变化 |
| 引导性 | 页面有没有学习路径 | 97 / 206 不在路径上（84 / 195） | 上期建议的两条新路径没建，本体与 RAG 是本期最活跃却没入口的领域 |

### 1. 准确性：没有新的落后点，上期两处外部事实已补上

- **漂移 0**：今天的迁移按来源文章逐条整理证据项，Claim 与文章同步。
- **张力（[[aca-sandboxes]]）**：仍是"产品站标 GA、官方 skill 与 SDK 标 preview"，上期已对照可靠性文档裁决 Claim 准确，维持原结论。
- **上期两处外部落后都已修**：[[graphrag]] 的 c12 写明官方仓库"largely in maintenance mode"；[[hybrid-linear-attention-architecture]] 的 c03、c05 已补 Qwen4 的稀疏注意力层。
- **本期外部核对**：OpenAI Skydive（12-14 发布）在 wiki 里已有 [[computer-use]] c22~c25 四条，12-18 已对照官方博客与系统卡附录核过，数字与适用条件一致；第三方文章说 Skydive 本周上了 Windows，未见官方说明，暂不改。
- **新的外部信号值得补一条（不是改错）**：本期 HF 上 Mistral 5 Nano Preview（NemoChonk-Nano-95B-A7B，12-17）模型卡写明是"GDP 线性注意力混合 + 512 专家 top-10 + MTP"，混合线性注意力从 Qwen 扩到 Mistral，可作 [[hybrid-linear-attention-architecture]] 的第三个实例。

### 2. 完备性：17 篇新文积压，分四组

| 组 | 文章 | 队列状态 | 动作 |
|---|---|---|---|
| Enterprise Knowledge Center 系列 | 01~05 | **未入队** | 入队提取：Claim 加文章与单独 RAG 的对比实验（05）是本期答不上问题的答案 |
| 流式视频论文 | StreamingVLM（0）~（3）、Thinking in Streaming Video（1）~（3） | 已入队（12-19、12-20） | 入队提取；论文类按统一标准抽 |
| 全双工与实时智能体 | Voice Live 18、19；Computer Use 11、12 | VL 已入队，**CU 11/12 未入队** | 入队提取：快慢分层、附和与原生全双工 |
| PKC 系列 04 | 用本体的眼光看 Mindforge | 已入队（12-21） | 入队提取 |

**厚度缺口 2 篇**：Vibe Coding 08《三层插件架构》（173 行）、09《开源框架融合实践》（169 行）各只出了 2 条 Claim。两篇都在 3 个节点的来源区里，可能是内容已被 [[three-layer-plugin-architecture]]、[[framework-selection]] 吸收但没标出处，**下次 `/extract-knowledge` 时逐段核对**，真漏抽再补。

→ 已把未入队的 7 篇（EKC 01~05、CU 11、12）和两篇厚度缺口写进 LOOP_STATE「待提取队列」。

### 3. 引导性：97 页不在路径上，最活跃的本体与 RAG 仍没有入口

本期新增 15 页（概念 12、方法 3），并掉 4 页。新页里 [[agentic-rag]]、[[pike-rag]]、[[og-rag]]、[[oa-rag]]、[[owl]]、[[semantic-layer]]、[[ontology-learning]]、[[apache-ossie]]、方法 [[llm-ontology-construction]]、[[rag-staged-rollout]] 全在路径外；加上 [[ontology-philosophy]]、[[fabric-iq]]、[[graphrag]]、方法 [[ontology-coverage-testing]]，**本体与 RAG 这一块有 14 页、100 条 Claim 不在任何学习路径上**（只有 [[enterprise-ontology]] 和 [[rag-architecture-comparison]] 被现有路径带到）。

整类不在路径上的还有：工程质量与测试（6/6）、沟通与表达（3/3）、思考与认知（2/2）、Vibe Coding（4/4）、AI FinOps（2/2）。

上期建议"新建本体与企业知识、思考训练两条路径，刷新 agent-runtime-platform"，**三项都没做**：`wiki/paths/` 自 12-07 以来没有新增或修改，agent-runtime-platform 里仍没有 [[aca-sandboxes]]、[[kata-containers]]。

→ 动作：**建路径** `/learning-path` 本体与企业知识（含 RAG 与 GraphRAG）；思考训练路径等 12-18、2027-01-03 两次深度思考回看后再建，路径里才有实践可引；**刷新** agent-runtime-platform。

### 4. 缺失性 · 验证缺口：624 条要换个看法

这期的"待验证"是脚本按证据项算出来的，和上期"置信度低于 0.7"不是一回事。全库 1316 条：已验证 169、可用 385、待验证 762（其中 active 609）。

active 的 609 条按证据拆开：

- **只有推断 584 条（96%）**：证据项只有"推断｜来源文章"。552 条是理论与方法类，32 条是产品与服务类。
- **只有单一二手来源 0 条**。
- **其他 25 条**：有其他证据但还不够升级。

按领域看，AI Agent 理论与架构 217 条最多，其次 LLM 推理与训练 61、语音 47、具身智能 33、本体 28、知识管理 27。

这说明一件事：**待验证不是"缺实验"，而是"文章里的推理还没有第二种证据"**。理论类论断做实验也改不了等级，能改的只有两条路：

- **人工审定**：说明里写"依据："，规则见 [[claim-based-schema]]。迁移时已列出好候选：本体哲学 12 条、PKC 设计、Loop 系列 02 外循环。
- **实践回看**：比如 [[critical-thinking]]、[[is-ought-problem]] 等 deep-thinking 到期回看后回写。

产品与服务类 32 条和技术类里能靠一次实验改结论的，仍是上期三项，加本期一项：

| 实验 | 改哪条 | 预期 |
|---|---|---|
| 同一模型在两个 harness 上跑同一批安全任务（参考 2612.09954 的五个评测） | [[model-harness-codesign]] / [[agent-harness]]"harness 当受控变量" | 待验证 → 可用（本人实测） |
| calc_x 上 agent-lightning 与 rllm 同 reward 对比收敛 | [[rl-infra-framework-selection]] | 待验证 → 可用 |
| 常驻入口加会话执行池最小原型 | [[resident-vs-session-agent-runtime]] | 待验证 → 可用 |
| 本机长会话压缩后提问原始细节，对照"只给摘要"与"摘要 + 原始记录检索" | [[context-engineering]] 压缩 Claim | 新增，待验证 → 可用 |

### 5. 缺失性 · 层级与名词缺口

**层级缺口 8 → 25 页**，分三类：

- **今天边审查的副作用（12 页）**：[[owl]]、[[opencli]]、[[skill-hub-ecosystem]]、[[confidence-calibration]]、[[brevity-constraints]]、[[requisite-variety]]、[[agent-zero]]、[[cost-per-task]]、[[data-flywheel]]、[[intelligent-dictation]]、[[ai-native-design-tools]]、[[video-production-route-selection]]。原来连着的组成 / 扩展边被判为类比而退役，或改成了"使用"。这是正确的结果，但它们现在找不到上层。比如 [[owl]] 应是 [[enterprise-ontology]] 里的表示语言、[[requisite-variety]] 应归 [[cybernetics-agent-design]]，要**补边**，不是恢复旧边。
- **决策没有归属概念（5 页）**：[[rl-infra-framework-selection]]、[[voice-agent-build-approach]]、[[prompt-optimization-tool-selection]]、[[architecture-constraint-over-agent-learning]]、[[wiki-over-rag-for-personal-knowledge]]。12-23 的规则已经写明"决策归入它所属的概念"，这五个决策还没有组成边，**补边**。
- **散点（8 页）**：[[terminal-multiplexer-for-ai]]、[[notion-as-ai-layer]]、[[global-workspace-llm]]、[[distributed-training-parallelism]]、[[global-secure-access]] 等沿用上期判断，暂不处理。

**名词缺口 52 → 68 个**，新增的十几个主要来自积压的那 17 篇：

- EKC 系列：`enterprise-knowledge-center`、`claim`、`knowledge-governance`；
- 流式视频论文：`streaming-vlm`、`video-understanding`、`thinkstream`、`rope`、`training-inference-codesign`；
- 全双工：`full-duplex`、`gpt-live`、`skydive`。

提取完再看是否真缺页。现在能判断的：`streaming-vlm` 与 `video-understanding` 七篇论文围绕同一主题，提取时很可能要建"流式视频理解"伞形页；`kv-cache` 是 [[prefix-caching]] 的别名缺失，**补别名**；`connector`、`dataverse`、`work-iq`、`power-platform`、`m365-copilot` 是 [[copilot-studio]] 的组成部分，按惯例作别名或 Claim 主体，不单独建页。

**孤立页 0**：`gap-stats.py` 原先只看节点自己写出去的边，把 [[communication]]、[[microsoft-ai-ecosystem]] 这类只有子节点指进来的根节点误判成孤立。本期改为进出两个方向都看。**暗引用 0**：唯一一处是 [[personal-knowledge-compiler-workflow-c03]] 里一条已标"失效"的历史证据项，指向已并入的节点，证据项只追加不删除，属于有意保留。

### 6. 答不上的问题

本期最活跃的两个领域是**本体与 RAG**（新增 10 页）和**知识管理 / EKC**（关系类型、打分规则当天重做），各问三个问题。

**本体与 RAG**

1. 为什么 GraphRAG、PIKE-RAG、Agentic RAG 能叠加，而不是三选一？——[[agentic-rag]] 摘要：三者分别改知识加工 / 索引 / 查询的不同环节。**能答**。
2. 什么时候不该上 GraphRAG？——[[graphrag]] 有"精确事实型问题不是 GraphRAG 的主场""问题分三类，只有两类需要图""路由比替换划算"。**能答**。
3. 什么时候根本不需要本体、直接 SQL 就够？——**答不上，连续两期**。上期已找到 NVIDIA auto-ontology README 的现成判断，没补进 [[enterprise-ontology]]。

**知识管理 / EKC**

1. 为什么 Claim 的等级要由脚本按证据算，而不让 LLM 直接给分？——[[claim-based-schema-c04]]。**能答**。
2. 什么时候一条关系该写"是一种"，什么时候该写"组成"？——`wiki/_relations.md` 有三句试读法，但它是规则文件，wiki 里没有节点或 Claim 讲本体里"部分与整体"和"子类与父类"的区分。**部分能答**，EKC 06 成文后从文章提取。
3. 什么时候 Claim 加文章比单独 RAG 好，什么时候单独 RAG 就够？——EKC 05 的对比实验有答案（单篇细节 RAG 就够；跨文章、要判断可信度时 Claim 加文章明显更好），但文章还没编译进 wiki。**答不上**，入队后就能答。

### 上期建议的落实情况

上期 5 条建议：

- **已落实**：准确性两处（GraphRAG 维护模式、Qwen4 稀疏注意力层）；语音补 Claim（[[cascaded-vs-e2e-voice]] c04、c07）。
- **没落实**：
  - **两条学习路径加一条刷新**；
  - **四条外部 Claim**：PAIR"压缩损伤集中在少数边界"→ [[context-engineering]]；Harness² → [[recursive-self-improvement]]；工具图记忆 → 记忆页；auto-ontology"什么时候直接 SQL 就够"→ [[enterprise-ontology]]。库里检索 `2609.36526`、`PAIR`、`Harness²`、`auto-ontology` 都没有命中；
  - **三项技术实验**：仍需 AKS 与 GPU 环境。

这四条外部 Claim 的全文上期已经读过，材料在上期报告里，这期不再重读，直接按上期结论补。只有 Harness² 一篇上期只读到摘要与引言，补的时候数字要标"仅摘要"。

## 二、内省总览（维度 1-3）

**规模**：164 概念 / 28 方法 / 14 决策，1316 条 Claim（上期 153 / 28 / 14，1225 条）。状态 active 1125、stale 188、outdated 3、conflicting 0（上期 active 1187、stale 36）。

> stale 从 36 涨到 188，是因为迁移后 stale 改由脚本按"时效类别超过复核周期，或只有推断的待验证"计算，不再靠人工标。conflicting 1 → 0：[[claim-based-schema]] 旧打分规则那条已被 c04 取代并退役。

### 覆盖广度（维度 1）

**新增 15 页**：

- 概念：[[agentic-rag]]、[[apache-ossie]]、[[human-ai-collaboration]]、[[inference-routing]]、[[microsoft-ai-ecosystem]]、[[oa-rag]]、[[og-rag]]、[[ontology-learning]]、[[owl]]、[[pike-rag]]、[[rlvr]]、[[semantic-layer]]；
- 方法：[[judgment-ledger]]、[[llm-ontology-construction]]、[[rag-staged-rollout]]。

**并掉 4 页**（同义词合并，登记在 retired-pages.txt）：ai-native-pipeline、harness-five-dimension-quality-gate、personal-knowledge-compiler-workflow、voice-cascaded-pipeline。

| 分类 | 页 | Claims | Claim/页 | 链到方法 | 单来源 | 待验证 | 成熟度 |
|---|---|---|---|---|---|---|---|
| AI Agent 理论与架构 | 58 | 435 | 7.5 | 3 | 11 | 284 | 2.24 |
| LLM 推理与训练 | 19 | 131 | 6.9 | 5 | 4 | 74 | 2.29 |
| Azure 与云平台 | 14 | 123 | 8.8 | 1 | 1 | 42 | **2.59** |
| 语音与实时交互 | 15 | 117 | 7.8 | 2 | 2 | 59 | 2.31 |
| 数据本体论 | 7 | 78 | 11.1 | 1 | 0 | 37 | 2.31 |
| 知识管理与工具 | 11 | 71 | 6.5 | 3 | 1 | 37 | 2.32 |
| 具身智能 | 6 | 40 | 6.7 | 0 | 0 | 33 | 2.09 |
| 工程质量与测试 | 6 | 21 | 3.5 | 1 | 4 | 13 | **1.64** |
| Vibe Coding 框架与工作流 | 4 | 13 | 3.2 | 0 | 0 | 9 | 1.67 |
| 思考与认知 | 2 | 19 | 9.5 | 1 | 0 | 19 | 2.05 |

决策页 14 页不在 index 的领域分类下，单独一组，成熟度 2.04。方法页按方法类型分组，表中略。"待验证"列换成了新口径，上期这一列是"低置信"。

- **只有概念没有方法的领域**：具身智能、Vibe Coding 仍是 0 页链到方法；工程质量与测试本期 1 页链到方法。
- **AI Agent 理论与架构** 58 页只有 3 页链到方法（5%），上期是 7 页（12%）。脚本只数节点自己写出去、指向方法的边，今天有几条边改了方向，下降原因没有逐页核对，下期用同一脚本再看。

### 认知深度（维度 2）

- **待验证 Claim**：active 609 条，96% 只有推断（见第一节第 4 小节），按领域和时效类别的拆分见上文；
- **单来源页 37 个**（上期 39），工程质量与测试 6 页里仍有 4 页单来源；新根节点 [[microsoft-ai-ecosystem]] 只有一个来源，作为归口页可以接受；
- **孤立页 0**（口径修正后，见第一节第 5 小节）；
- **只有概念没有方法的领域**：同上节。

### 知识成熟度（维度 3）

按 Claim 数加权的平均成熟度 **2.26 / 3.0（🌳 成熟）**，上期 2.47。分布：精通 64、成熟 83、成长 56、萌芽 3。

**这 0.21 的下降几乎全部来自"证据等级"一项换了尺子**。上期这一项按置信度均值计分，大部分 Claim 在 0.7 以上，拿 3 分；本期按"可用 + 已验证占比"计分，全库这个占比是 42%，大部分节点只拿 2 分。其余五项（Claim 数、来源、关联、方法、实践）计分规则没变。以后各期都用新口径，**本期 2.26 是新基线**，和上期不直接比。

- 最成熟的大类：Azure 与云平台 2.59；
- 最薄弱的大类：工程质量与测试 1.64 和 Vibe Coding 1.67，都是单来源多、没有路径；
- 萌芽 3 页（上期 0），具体是哪几页本期没有单独列出。

## 三、GitHub 趋势对标（维度 4）

信号 A（90 天、30 天新锐各 20、15 个）与信号 C（7 个核心关键词 × 半年新锐 / 近 7 天活跃各 10 个）共 133 个仓库，按 velocity 排序。剔除了与你的领域无关的，如系统工具、下载器、成人内容、刷星嫌疑的仓库：

| 趋势主题 | 代表仓库 | Stars | Velocity（⭐/天） | 创建 | 信号 | wiki | 建议 |
|---|---|---|---|---|---|---|---|
| Skydive 的开源替代（语音加屏幕桌面 agent） | walidboulanouar/freefall | 41.0k | 5120 | 12-15 | A B C | 🔶 | 补充 |
| 验证优先的编程语言 | anthropics/rattle | 31.9k | 5325 | 12-17 | A B | ❌ | 观望 |
| 为 agent 重写的专用工具（无头 3D 建模） | wrong-nebula/sculta | 36.5k | 1737 | 12-02 | A C | ❌ | 观望 |
| 按原版对照重写软件 | storytold/craft-anything、erkamyaman/rust-anything | 55.1k / 18.1k | 1040 / 490 | 10-31 / 11-16 | A C | ❌ | 观望 |
| DeepSeek Harness 生态 | Ebony-Vinyl/dsh-our-free-model、deepseek-ai/dsh-superagent-prototype | 101k / 25.7k | 1124 / 485 | 09-24 / 10-31 | A C | 🔶 | 无 |
| coding agent 车队 | stablyai/orca | 207k | 735 | 03-17 | B C | 🔶 | 无 |
| 自动渗透测试 agent | BaaRai/ARTEX、BitterSecurity/Decepticon | 50.3k / — | 662 / 周增 9.5k | 10-08 / — | A B | ❌ | 观望 |
| 设计品味类 skill | heydamir/unslop | 33.1k | 602 | 10-29 | A C | ❌ | 观望 |
| 一个入口切换各家订阅 | yetone/magpie | 51.5k | 566 | 09-23 | C | 🔶 | 无 |
| 本地语音工作室（ElevenLabs 替代） | debpalash/VoiceStudio | 134k | 521 | 04-09 | C | ❌ | 观望 |
| 程序化视频（agent 剪辑） | heygen-com/hyperframes、Leonxlnx/cinetic | 113k / 周增 4.3k | 391 / — | 03-10 / — | B C | ✅ | 无 |
| agent 搜索引擎与 MCP | xerj-org/xerj | 28.0k | 159 | 06-30 | C | 🔶 | 无 |
| 文件即本体的知识库 | gogoymh/ontology-anything | 1.8k | 107 | 12-06 | C | 🔶 | 观望 |

两个值得展开的：

- **freefall** 12-15 创建，8 天 4.1 万星，gittrend 12-20 的 AI agent 榜按 velocity 排第一。它是 OpenAI Skydive（12-14 发布）的开源替代：语音加屏幕流送进任意模型，边说边点。同周还有 DeskDive 等几个同类仓库。wiki 的 [[computer-use]] 已有 Skydive 四条 Claim；你自己的 Computer Use 系列 11《自己做一个 Skydive》、12《实时智能体的快慢分层》正好是这件事，**但这两篇还没进 wiki**。这是本期外部热点和内部积压最直接的交汇。
- **anthropics/rattle** 12-17 发布，是一门类 Rust 的依赖类型语言，配 AnTT 证明系统和 x86 形式模型，目标是"让 AI 写的代码能被证明到机器码层面都正确"。README 开头写明：研究预览，不维护，不接受贡献，未做安全审计；主分支只有一个提交。热度很高，但离能用还远，作为"AI 写代码之后怎么验证"这条线的信号观望。

**周榜与月榜（信号 B）**：OSSInsight 在 12-04 关站，本期改用以下来源：

- gittrend.io（按 velocity 排）、whatstrending.ai（MCP 周增量）；
- 三份周榜汇总：YouTube 周榜 12-21、tommyz.blog 12-14~19、note.com 12 月第三周；
- arielshakaramiro/trending-ai-repos 与 agents-radar 的日报 issue。

主要内容：

- **12-13 ~ 12-21 周增量**：
  - stablyai/orca +19,640（连续三期第一，但增速开始回落）；
  - Argus +11,319（Windows 任务管理器）；
  - Decepticon +9,491（自主渗透 agent，周榜第一）；
  - context-mode +6,461（工具输出不进上下文，存本地全文索引按需取）；
  - magnitude +5,835（模型拆到 GPU、内存、SSD 上跑）；
  - claude-code-best-practice +4,495；
  - cinetic +4,287；
  - openai/plugins +3,746。
- **12-14 ~ 12-19 的主题**：agent skills 与插件霸榜。mattpocock/skills 352k、superpowers 338k、ECC 324k 都在三十万星以上；OpenAI 的 Codex 插件目录、Google 的 Gemini skills 也上了榜。
- **RAG 与记忆（agents-radar 12-01 ~ 12-16）**：
  - graphify 160k（AST 确定性解析，无向量库）；
  - claude-mem 123k；
  - ragflow 95.5k（自称 agent-native 上下文基础设施）；
  - headroom 82k（压缩工具输出与 RAG 分块）；
  - mem0 70.5k；
  - PageIndex 41k（无向量 RAG）；
  - hindsight 12-11 单日 +2,235。
- **MCP（whatstrending 12-14 ~ 21）**：OpenCLI +330、playwright-mcp +284、github-mcp-server +179；codebase-memory-mcp 49.8k（12-08）。
- **语音框架**：pipecat 17.9k、livekit/agents 15.6k，都在 12-18 有提交。

**热度覆盖率**：上面 13 个主题里 wiki 已覆盖 1 个（✅）、部分覆盖 6 个（🔶）、未覆盖 6 个（❌）。未覆盖的都是"为 agent 重写工具""渗透测试""验证语言"这类与你主线关系弱的方向，按重要性只建议观望。

## 四、arXiv 前沿对标（维度 5）

Tavily `site:arxiv.org` + `time_range=month`，6 个领域各 1 次，共 60 条结果。要据以补 Claim 的 5 篇打开了 HTML 全文核对，其余标"仅摘要"。

| 论文 | 时间 | 核心贡献 | 类型 | wiki | 相关性 | 建议 |
|---|---|---|---|---|---|---|
| You Don't Need Long Context, You Need the Record（2611.39334） | 11-29 | 4 名工程师真实 coding-agent 会话的压缩点，309 题：压缩后的上下文只保留 6% 精确答案、40% 大意答案；只留原始记录加检索 0.94，默认压缩 harness 0.85；带着摘要时 48% 的大意题不去检索 | 实验论文；作者来自 CtrlB 公司，检索工具是其产品 | 🔶 | 高 | 补 Claim |
| More Than Just a Model: Evaluating the Effect of Agent Harnesses on Safety（2612.09954） | 12 月 | 4 个模型 × 3 个开源 harness、厂商 CLI 与参考 harness × 5 个安全评测：每个模型、每个评测都出现 ≥10 个百分点的变化，欺诈隐瞒最多差 46 点；方向和幅度不一致，prompt / 工具消融的效果随模型和任务变 | 实验论文 | 🔶 | 高 | 补 Claim |
| X-Live: Concurrent Speaking and Acting in Real-Time Voice Agents（2612.14829） | 12 月 | 前端动作门控双分支，说话与工具调用并行；AsyncVoiceBench Pass@1 0.470 对最强外部基线 0.230，FDB v3 开源第一 | 实验论文；AsyncVoiceBench 是作者自建 | 🔶 | 高 | 补 Claim |
| Authorizing Agent Tool Calls on Clean Model State（2612.15274） | 12-09 | Escrow：在推理服务层按来源给 token 打标，读过不可信数据后，有副作用的调用要由"读之前的干净状态"分叉复核目标一致才执行；完成率与逐次询问相当，询问少 15~19%，吞吐在最强基线 12% 内 | 实验论文 | ❌ | 高 | 补 Claim |
| More Agents, More Echo（2612.24280） | 12-15 | 事实分散在各 agent 时，多 agent 会跟着共享事实走；4 → 17 个 agent 时默认准确率 30.0% → 10.2%；告诉 agent"谁持有什么"的 back-channel 提高 40~76 点且更省 token，对 orchestrator-worker 同样成立 | 实验论文 | ❌ | 中 | 补 Claim |
| AmphionLive（2612.13684）、Fish Audio Realtime1-Mini（2612.21664）、Sophon-Realtime v2（2612.12517） | 12 月 | 开源全双工语音集中发布：80ms 帧上做 listen / speak / tool-call / yield 决策；Realtime1-Mini 在 τ-Voice 2.0 上 80.7；Sophon 边说边想，BBA 97.1（自测） | 技术报告，仅摘要 | 🔶 | 中 | 了解 |
| Spec2Repo（2612.13254）、SWE-Quant（2612.21946）、sudo L7（2611.30517） | 12 月 | 从规格建整个仓库：最佳模型能力通过 73.2% 但整题只 8.7%；量化金融任务最佳 53.5%；staff 级任务 Fable 5.2 52.2% | 基准论文，仅摘要 | 🔶 | 中 | 观望 |
| Long-Horizon Security, Short-Horizon Benchmarks（2612.26529） | 12 月 | 150 个 guardrail 基准的综述：长程安全问题用的是短程基准 | 综述，仅摘要 | ❌ | 中 | 观望 |
| Self-Context（2612.01681）、Hinge（2612.23859）、Remembering Is Not Being Right（2612.11030） | 12 月 | 压缩不可逆、agent 持有状态但不检查状态是否还对 | 实验论文，仅摘要 | 🔶 | 中 | 观望 |

- **方法论差距**："压缩后还要能回查原始记录"在 [[context-engineering]] 里只有方向性的说法，2611.39334 第一次给了真实会话上的数字，还观察到"有摘要反而不查"这个反直觉现象。它和上期没落地的 PAIR（"损伤集中在少数几次压缩"）放在一起，正好凑成压缩这条 Claim 的两个适用条件。注意作者有利益相关，数字记明出处与样本（4 名工程师、309 题）。
- **评估框架缺失**：wiki 里讲 harness 影响的 Claim 都在能力分数上；2612.09954 把它推到安全评测——安全结论也要限定在测过的 harness 配置上。这直接影响企业客户"某模型安全评测通过"能不能搬到自己的 agent 上，补进 [[agent-harness]]。
- **授权**：[[relationship-based-access-control]] 讲的是"谁能调这个工具"，Escrow 讲的是"读过不可信数据之后，这次调用的目标是不是用户本来想要的"。两者是两层，可以作为 [[agent-runtime]] 治理平面的补充。

## 五、HuggingFace 模型近期动向（维度 6）

信号 D、E 共 21 组查询、660 条，另加 trendingScore 前 40。Python 的证书校验在本机失败，改用 curl 重采，见采集记录。去重后 498 个模型，近 90 天新建 144 个。

| 排名 | 模型 / 技术 | Velocity（❤️/天） | 创建 | 一句话要点 | 重要性 |
|---|---|---|---|---|---|
| 1 | Qwen/Qwen4-35B-A3B | 568 | 12-03 | 上期已记：全注意力层换成稀疏注意力，GGUF 版下载四千万 | 🟡 |
| 2 | deepseek-ai/DeepSeek-V4.1-Flash-1214 | 435 | 12-12 | 第三次迭代，自述主题是 KV cache 压缩，1M 上下文；另发了 Rust 写的提示格式与解析库 | 🟡 |
| 3 | mistralai/NemoChonk-Nano-95B-A7B-Preview（Mistral 5 Nano） | 350 | 12-16 | 与 NVIDIA 联合预训练；GDP 线性注意力混合 + 512 专家 top-10 + MTP，MXFP8 训练，单卡 H100、1M 上下文 | 🔴 |
| 4 | thinkingmachines/Inkling-2-Mini | 133 | 11-17 | 26.4B / 3.4B 激活；中间 12 层共享权重跑三遍的循环 transformer；NVFP4 + MXFP8 混合精度单检查点 20GB | 🔴 |
| 5 | Nanbeige/Nanbeige4.3-3B | 122 | 12-08 | 3B 小模型，upcurrent 标为 Agents 类 | 🟢 |
| 6 | meta-models/Muse-Glimmer-1.5-30B | 121 | 12-10 | 社区版 GGUF 用 Block-GPTQ 加只调缩放的量化感知蒸馏，3 bit 比官方 4 bit 小 28% 且更接近原模型 | 🟡 |
| 7 | ACE-Music/ACE-Music-V1-Flash | 116 | 12-11 | 本地文生整首歌，流式生成快于播放 | 🟢 |
| 8 | Amazon-FMR/Ergo | 115 | 11-23 | 上期已记 | 🟢 |
| 9 | nvidia/Nemotron-Labs-Cascade-3-30B-A3B | — | 12-18 | trendingScore 前五，30B-A3B | 🟢 |
| 10 | fishaudio/realtime1-mini-thinker | — | 12-11 | 开源全双工语音 agent 的推理模型，GGUF 版一周 3.4 万下载 | 🟡 |

**领域新变化（信号 E）**：

- **LLM**：12 月三家同时发 30B 级 MoE 加混合注意力：Qwen4（稀疏注意力层）、Mistral 5 Nano（线性注意力）、Inkling-2（循环层加局部 / 全局）。"少数层精确注意力、多数层廉价"已经是主流设计，[[hybrid-linear-attention-architecture]] 的判断继续成立。
- **语音**：按 likes 排的 ASR / TTS 榜仍是 Whisper、Kokoro、VibeVoice 这些老模型，新动向在"全双工"关键词下——realtime1-mini、RightNowAI duplex-v0、Trelis duplex 系列、google magenta-realtime-3 都在 11 月底到 12 月中发布。
- **代码与 Agent**：function-calling 关键词下全是 2023~2024 的老模型，函数调用已是基座标配，这个关键词以后可以不再单列。

**技术方法动态（信号 F）**：

- **量化感知蒸馏（QAD）成为发布方式**：BF16 教师给 token 级目标，训练低精度权重去贴合。nvidia 的 NVFP4-QAD 系列、Muse-Glimmer 社区版都这么做；Inkling-2 直接以 NVFP4 + MXFP8 混合精度发布。
- **选型共识**（lium.io、cloudgpu 两篇第三方文章，与 vLLM 文档一致）：
  - Hopper 及以上先上 FP8；
  - 放不下再用 4 bit 的 AWQ / GPTQ；
  - GGUF 只给 llama.cpp / Ollama，vLLM 自称其 GGUF 支持"highly experimental"；
  - NVFP4 只在 Blackwell 上有原生内核。
- **微调**：社区主流仍是 QLoRA（NF4 + r64）；一份模型卡报告 LoRA 合并后转 GGUF Q4_K_M 准确率几乎不变（93.7 对 93.8，单任务个案）。
- **新训练范式**：本期没有看到 DPO 之后的新对齐方法成为热点。

**值得关注的新趋势（按重要性）**：

1. 🔴 混合注意力加 MoE 成为 30B 级开源模型的共同设计，三家同月发布。
2. 🔴 低精度从"发布后社区量化"变成"官方以 FP4 / FP8 混合精度发布、用 QAD 训练"。
3. 🟡 开源全双工语音模型密集发布，且自带 GGUF。
4. 🟡 循环 transformer（共享权重多跑几遍）进入可下载的产品级模型。

## 六、近期趋势综合（维度 7，按重要性）

🔥 多源验证：

1. 🔴 **压缩之后要留原始记录可回查**（arXiv + GitHub）：2611.39334 的数字，加上 context-mode（周增 6.4k）、headroom、claude-mem 的热度，"不把东西塞进上下文、按需取回"是本期最一致的方向。→ [[context-engineering]] 补 Claim，连同上期 PAIR 一起写成压缩 Claim 的两个适用条件。
2. 🟡 **全双工语音：说话和调工具拆成两路**（arXiv + HF + GitHub）：X-Live 双分支、AmphionLive、Realtime1-Mini 与一批 duplex 模型同月出现，GitHub 上 freefall 把语音加屏幕做成了桌面 agent。→ [[turn-taking]] / [[cascaded-vs-e2e-voice]] 补 Claim；更直接的是先把你自己的 Voice Live 18/19、Computer Use 11/12 提取进来，它们已经写了"前台后台""快慢分层"。

📈 单源突出：

3. 🔴 **harness 换了，安全结论也会变**（arXiv）→ [[agent-harness]] 补 Claim；再加上"同模型两个 harness 跑安全任务"的实验（第一节第 4 小节）。
4. 🟡 **Skydive 一周内出现开源替代并登顶**（GitHub）→ 了解概况，等 CU 11/12 提取时一并对照。
5. 🟡 **授权下沉到推理服务层**（arXiv）→ [[relationship-based-access-control]] 补一条，写清"授权调用方"和"复核调用目标"是两层。
6. 🟡 **多 agent 的"回声"陷阱**（arXiv）→ [[orchestrator-pattern-multi-agent]] 补一条，注明是 4 个中小模型上的实验。
7. 🟡 **FP4 / FP8 混合精度与 QAD**（HF）→ 了解概况；[[hybrid-linear-attention-architecture]] 补 Mistral 5 Nano 一例。
8. 🟢 Skills 合集霸榜、记忆层仓库暴涨、自主渗透 agent 连续登顶、Rattle 验证语言（GitHub）：观望。

## 七、学习建议

先内部、后外部：

1. **准确性**：无需复核。[[hybrid-linear-attention-architecture]] 补 Mistral 5 Nano 作第三个实例。
2. **完备性**：
   - **入队提取** 17 篇积压，其中 EKC 01~05、Computer Use 11/12 本期新入队；
   - 提取时核对 Vibe Coding 08/09 的厚度；
   - 先提 EKC 05 和 CU 11/12，它们分别回答了本期"答不上的问题"和本期最热的外部趋势。
3. **引导性**：**建路径**"本体与企业知识（含 RAG）"；**刷新** agent-runtime-platform；思考训练路径等深度思考回看后再建。
4. **缺失性**：
   - **补边**：5 个决策节点各连到所属概念；12 个今天失去上层的节点各补一条正确的上层边，先做 [[owl]] → [[enterprise-ontology]]、[[requisite-variety]] → [[cybernetics-agent-design]]；
   - **补别名**：`kv-cache` → [[prefix-caching]]；
   - **人工审定**：本体哲学 12 条、PKC 设计、Loop 外循环这几组理论类 Claim。
5. **外部补 Claim**：
   - 上期四条直接补：PAIR、Harness²（数字以摘要为准）、工具图记忆、auto-ontology 什么时候直接 SQL 就够；
   - 本期五篇：2611.39334 → [[context-engineering]]；2612.09954 → [[agent-harness]]；X-Live → [[turn-taking]]；Escrow → [[relationship-based-access-control]]；Echo → [[orchestrator-pattern-multi-agent]]。
6. **做实验**：本机长会话压缩对照（新增，成本最低）；同模型两个 harness 跑安全任务。

### 当天已处理

- **统计脚本口径修正**：`structural-gaps.py` 的层级关系加上 is-a；`gap-stats.py` 的孤立页改为进出两个方向都没有边才算。
- **LOOP_STATE**：EKC 01~05、Computer Use 11/12 入待提取队列；Vibe Coding 08/09 记为厚度待核对。
- **topics.yml**：新增 `computer-use`（Computer Use 与桌面 agent，line agent）。

## 附：采集执行记录

- **内省**：`structural-gaps.py` 八节输出，`gap-stats.py` 计算分类、成熟度、暗引用；两个脚本先按 12-23 新加的 is-a 与"根节点只有进来的边"修正口径再跑。待验证拆分用 `claims.py` 的 `load_claims()` 按证据项类型统计。新增与并掉的页用 `git log --since=2026-12-07 --diff-filter=A/D` 对照。
- **GitHub 信号 A、C**：gh api 90 天新锐 20 个、30 天新锐 15 个，7 个核心关键词 × 半年新锐 / 近 7 天活跃各 10 个，共 16 组全部成功，合并 133 个仓库，按 trend_score 与 velocity 排序。
- **GitHub 信号 B**：Tavily 检索 trending 周榜、`ossinsight OR star-history`、AI agent、语音、MCP、Claude Code skills 与 vibe coding、RAG 与记忆，共 7 次。**`ossinsight` 一路失败**：OSSInsight 已于 12-04 关站、API 停止，检索只返回关站公告；改用 gittrend.io、whatstrending.ai、三份周榜汇总、trending-ai-repos 与 agents-radar 日报。Rattle 与 Skydive 另各检索一次，核对发布日期与 README 声明。
- **arXiv**：Tavily `site:arxiv.org` + `time_range=month`，6 个领域各 1 次，均有结果。表中"补 Claim"的 5 篇用 tavily_extract 打开 HTML 全文，核对了数字、样本与适用条件；其余标"仅摘要"，建议只到了解 / 观望。
- **HuggingFace 信号 D、E**：第一次用 Python urllib 跑 21 组查询，**全部因本机证书校验失败（CERTIFICATE_VERIFY_FAILED）返回空**；改用 curl 重跑，21 组 660 条全部成功。另加 trendingScore 前 40，以及 duplex、realtime、Realtime1、thinkingmachines、NVFP4、QAD 六个补充查询。Inkling-2-Mini、Mistral 5 Nano、DeepSeek-V4.1-Flash-1214 读了模型卡原文，架构与精度都来自模型卡。
- **HuggingFace 信号 F**：5 次 Tavily 检索，均有结果；HF 博客类结果偏少，多为模型卡与论坛，量化选型取自两篇第三方文章并与 vLLM 文档说法对照。
- **上期建议落实核对**：在 `wiki/claims/` 检索 PAIR、`2609.36526`、Harness²、auto-ontology、工具图记忆、`36.95` 等关键词，`wiki/paths/` 用 git log 核对 12-07 之后的改动。

### 交付前自检

| 步骤 | 状态 |
|---|---|
| 1 获取日期 | 已做 |
| 2 读 wiki 现状与上期基线 | 已做 |
| 3 信号 A / B / C | 已做；B 的 ossinsight 失败已说明并替代 |
| 3 arXiv 六个领域 + 全文核对 | 已做；5 篇全文、其余标仅摘要 |
| 3 信号 D / E / F | 已做；Python 证书失败，已改 curl 重采 |
| 4 维度 1 覆盖广度（含暗引用、新增 / 减少） | 已做 |
| 4 维度 2 认知深度（单来源、待验证按领域与时效拆分、孤立、只有概念的领域） | 已做；"只有单一二手来源"为 0 |
| 4 维度 3 成熟度（概念级与分类级） | 已做；口径变化已说明 |
| 4 维度 4~7 | 已做 |
| 4 维度 8 八节判读 + 答不上的问题 | 已做 |
| 5 保存报告、trends 校验 | 已做（check-gap-trends.py 通过） |
| 6 更新日记 | 已做 |
