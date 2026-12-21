---
title: "LLM-as-a-Judge（三层正交评估模型）"
created: "2026-08-03"
updated: "2026-12-18"
tags:
  - wiki
  - concept
  - evaluation
  - llm-judge
  - reward-design
aliases:
  - "LLM Judge"
  - "Evaluator"
  - "评估器"
related:
  - "[[automatic-prompt-optimization]]"
  - "[[generation-evaluation-separation]]"
  - "[[reward-design-three-inputs]]"
  - "[[end-of-turn-detection]]"
  - "[[system-one-model]]"
  - "[[video-model-test-plan]]"
---

# LLM-as-a-Judge（三层正交评估模型）

## 摘要

LLM-as-a-Judge 是用通用 LLM 充当评估裁判的方法，2024 年后成为开放式任务评估的主流。理解 evaluator 领域的钥匙是**三层正交模型**：Layer 1 Judge（谁来评：Human/Rule/Metric/LLM）× Layer 2 Strategy（怎么评：Pointwise/Pairwise/Listwise/Reference-based/Reference-free）× Layer 3 Criteria（评什么：Accuracy/Groundedness/Safety…，[[rubric]] 是其组织形式）——三层独立组合，绝大多数概念混乱来自把三层压成一层。

2025 年后研究重心从"怎么让 LLM 打分"转向 **Judge Reliability（打的分能不能信）**——position/verbosity/self-preference 等偏差与校准问题，直接决定评估信号能否进一步充当训练信号（reward）。

## Claims

### Claim: Evaluator 有三个正交维度——Judge（谁评）× Strategy（怎么评）× Criteria（评什么），不应压成一棵树
- **ID**：llm-as-a-judge-c01
- **来源**：[[Evaluator概念全景]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：Evaluator Judge Strategy Criteria

> 换 Judge 不换标准（GPT judge 换人工，rubric 可不变）；同一 judge 既能 pointwise 也能 pairwise；换一套 rubric，同一 judge 就从客服评估器变成医疗评估器。很多 Survey 和产品文档把三层画成同一棵分类树，是概念混乱的根源。

### Claim: Judge 四种实现各有定位——Human 是校准锚点、Rule/Metric 零噪声优先、Reward Model 与 LLM Judge 边界正在收敛
- **ID**：llm-as-a-judge-c02
- **来源**：[[Evaluator概念全景]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：Judge 实现 Reward Model

> Human 是黄金标准但贵且慢，定位是校准锚点而非日常工具（所有自动 judge 的终极指标是 Agreement with Humans）；能用确定性规则评的信号（格式、可执行性、精确匹配）永远优先用 Rule/Metric（零噪声，与 [[reward-design-three-inputs]] "确定性规则分白送零噪声信号"一致）；专训 reward model（PairRM/Prometheus）走向 rubric 化可解释化、通用 LLM judge 走向 RL 训练强化（J1），两条线在收敛。

### Claim: 产品层与研究层是两套话语——Rubric Evaluator = LLM Judge + Rubric + Prompt Template + Scoring Logic
- **ID**：llm-as-a-judge-c03
- **来源**：[[Evaluator概念全景]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：Rubric Evaluator LLM Judge

> 研究层（Survey 分类）把 Rubric-based 放在 LLM-as-a-Judge 之下（judge 的一种策略配置）；产品层（Azure AI Foundry）把 Rubric Evaluator 作为打包组件直接调用——内部就是 LLM judge 对加权维度逐维打 1~5 分并给理由，加权平均后归一化到 0~1，Foundry 把它作为 Agent 评估推荐主指标。两种画法都对，只是抽象层次不同。基于 Foundry 官方文档核对。

### Claim: Judge Reliability 八类偏差是 reward 噪声 σ_noise 的具体来源——研究重心已从"怎么打分"转向"分能不能信"
- **ID**：llm-as-a-judge-c04
- **来源**：[[Evaluator概念全景]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：Judge reliability 偏差

> Consistency（同答案打十次漂移）、Position Bias、Verbosity Bias、Self-Preference（GPT 偏爱 GPT）、Style Bias、Prompt Sensitivity、Calibration 错位、Agreement with Humans——这张清单把 [[reward-design-three-inputs]] 里抽象的"judge 噪声 σ_noise"拆成可对症的病灶。评估噪声顺训练管道放大：APO 摆动第一大原因是评估噪声而非算法（见 [[automatic-prompt-optimization]]），"把 judge 做稳"（多次采样取均值、拆分维度、rubric 锚点）是评估和优化共同的地基。

### Claim: 评估策略与下游 Optimizer 有天然配对——选评估策略时就已经在选优化路线
- **ID**：llm-as-a-judge-c05
- **来源**：[[从Evaluator到Reward-Function]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：评估策略 Optimizer

> Pointwise ↔ PPO/GRPO 的标量 reward；Pairwise ↔ DPO 的偏好对（人比较两个比给绝对分更稳，Chatbot Arena 用 Elo 的原因，但喂标量训练循环需 Bradley-Terry 转换）；Reference-based ↔ RLVR 的可验证 reward（有 GT 才有零噪声路线，无 GT 才需要 rubric + LLM judge 近似）。Reference-based/free 这条分界线直接决定下游优化技术选型。

### Claim: judge 的时延与知识边界决定其在实时链路中的位置——EOU 洗触发、judge 做决策；视频域新实例：物理合理性判官
- **ID**：llm-as-a-judge-c06
- **来源**：[[Voice-Live系列08：应答门控]]、[[世界模型系列05：像素路线与Cosmos]]
- **首次出现**：2026-09-24
- **最近更新**：2026-09-25
- **置信度**：0.75
- **状态**：active

> 语音轮次场景给 judge 定位补上时延/知识两条边界：LLM 做 end-of-turn 判断是错位（每次停顿都等一次几百 ms 往返、且读不到语调）；EOU 小模型做任务完成判断不可能（不知道题目）——正确叠法是 EOU 洗干净 `speech_stopped` 触发、LLM judge 决定接下来干什么：**judge 不该放在 Speech 层实时路径上**。judge 输出结构化 JSON（complete/partial/off-topic）并与 speaker 分离，是追问可控的结构前提。另一域新实例：Cosmos Reason 在 WFM 合成数据管线里当物理合理性判官（生成→过滤→再入库，"否则是用幻觉污染训练集"）——视频域的 Rule/Metric 之外首个物理常识 judge 样本。

### Claim: 左栏开放式生成没有 ground truth 只能靠 LLM judge——它是 RLHF 的推理时版本；右栏任务优先接程序化验证器，judge 退为兜底；typed 决策模型是同一判断层的另一种实现
- **ID**：llm-as-a-judge-c07
- **来源**：[[FinOps系列02：数据飞轮与RSI]]、[[TypeSafe-Jev：可校准的决策原语]]
- **首次出现**：2026-09-26
- **最近更新**：2026-09-28
- **置信度**：0.7
- **状态**：active

> 两变量坐标（[[cost-per-task]]）下：研究报告、代码风格、对话质量等左栏任务无 ground truth，评估只能是主观分——LLM-as-a-Judge 就是 RLHF learned reward model 在推理时的形态，覆盖面宽但可被投机、在离线回放里无法重新获得，因此难驱动 RL/RSI；右栏任务（报税 accept/reject、数据录入对源单据、QA 测试结果）有客观信号，评估应优先接 RLVR 式验证器，"客服回复是否得体"这类写不出验证器的才退回 judge。落地（FinOps 系列 03）：左栏桶 judge + 抽样人工校准，右栏桶每桶回答"写得出验证器吗、信号延迟多久"，答不出的暂不进优化阶梯 L2。另一维对照：judge 通过 LLM 生成文字做评估（有 rationale、可思维链、秒级、RLHF 训练的自报置信不与正确率对应），[[system-one-model]] 通过 typed decision 做判断（无理由、单次前向、校准是训练目标）——同一判断层的两种实现，DataCamp 的组合建议是 typed 决策做快速分类/路由层，困难 case 交 reasoning 模型。

### Claim: 机器偏好不等于可用——视频评审模型每批都能选出一条，包括人一条都不要的批次；它只看静帧，看不见脸的变形、听不到节拍、判断不了口型，重复换序也不增加样本
- **ID**：llm-as-a-judge-c08
- **来源**：[[Media-Generation系列05：用关键帧纠错重拍长镜头]]、[[Media-Generation系列06：只改文字还是只改画面]]
- **首次出现**：2026-12-17
- **最近更新**：2026-12-18
- **置信度**：0.6
- **状态**：active
- **证据类型**：实测经验

> 06 作者明确选了三次首选，只有一次与 Astra 部分一致（2/4），另两次 0/4；第 04 批 Astra 四次换序都选同一条，理由谈的是踢腿、转向、鞋是否出框，提到外观只说"较稳定"，作者因四条人脸都变形全部否决；作者偏好 01B 是因为踩点，Astra 看不到声音。口径上：每批四次看的是同样四条片，96 次换序不是 96 个样本；评审模型兼任诊断者与修订文字的作者，隐藏标签挡不住对自己改过的画面的偏好；四个展示位置被选次数也不均（第三位 30 次、第一位 19 次）。05 的 20/24、06 的 58/96 都不能报成生成成功率。这是 [[generation-evaluation-separation]] 的反面实证：评估者与生成者没分开时，评估只剩相对排序。

## 冲突与演进

- 2026-08-03：概念篇 + 链路篇两篇成文，三层正交模型与 Judge Reliability 议题入库。ChatGPT 讨论中引用的 "RUBRIC-ARROW"、"C2" 两篇论文经核实不存在（幻觉引用），已替换为已核实论文（Survey 2411.15594 / 2411.16594 / 2412.05579 / 2507.21504 / MRRG 2607.01830）。
- 2026-09-28：注入 FinOps 系列 02 + Jev 文 Claim——judge 在两变量坐标里的定位（左栏唯一评估手段、右栏兜底）与 typed 决策模型的对照；Reliability 议题新增"自报置信度无训练目标约束"一条具体来源。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 5
- 2026-12-18：注入视频复测域实证一条（Media Generation 系列 05、06：机器偏好 ≠ 可用）。

## 关联概念

- [[generation-evaluation-separation]] — `implements` judge（评估者）与被评估的生成者分离是该原则在评估层的体现；judge ≠ policy 是 reward hacking 第一道防线
- [[reward-design-three-inputs]] — `grounds` Reliability 偏差清单为该方法的 σ_noise 测量与降噪决策（拆分 judge、多次取中位数、≥85% 盲选一致率）提供依据
- [[automatic-prompt-optimization]] — `constrains` judge 噪声直接决定 APO beam search 排序的可信度，是摆动的第一大原因
- [[end-of-turn-detection]] — `contrasts` EOU 小模型（几十 ms、不知任务）与 LLM judge（几百 ms、知道任务）叠放不替代
- [[system-one-model]] — `contrasts` 两种判断层实现：LLM 生成式评估（有 rationale、可推理、校准差、秒级）vs typed decision（无理由、单次前向、校准即训练目标、亚秒级）
- [[video-model-test-plan]] — `constrains` 视频复测里机器评审只能给相对偏好，可用性门槛要由人工定

## 来源日记

- [[2026-08-03-周一]] — rubric 与 evaluator 概念梳理主任务，概念篇 + 链路篇两篇成文
- [[FinOps系列02：数据飞轮与RSI]] — 左栏无 ground truth 靠 judge、右栏 RLVR 式验证器、judge = RLHF 推理时版本
- [[TypeSafe-Jev：可校准的决策原语]] — LLM 自报 confidence 字段无训练目标约束；与 System One 模型的判断层对照
- [[Media-Generation系列05：用关键帧纠错重拍长镜头]] — 评审模型兼任诊断者、半秒抽帧漏动作、盲评选择不是成功率
- [[Media-Generation系列06：只改文字还是只改画面]] — 人工与机器首选分歧、全票选中而人全否、位置偏好

