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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[llm-as-a-judge-c01]] Evaluator 有三个正交维度——Judge（谁评）× Strategy（怎么评）× Criteria（评什么），不应压成一棵树（待验证 · active）
- [[llm-as-a-judge-c02]] Judge 四种实现各有定位——Human 是校准锚点、Rule/Metric 零噪声优先、Reward Model 与 LLM Judge 边界正在收敛（待验证 · active）
- [[llm-as-a-judge-c03]] 产品层与研究层是两套话语——Rubric Evaluator = LLM Judge + Rubric + Prompt Template + Scoring Logic（待验证 · active）
- [[llm-as-a-judge-c04]] Judge Reliability 八类偏差是 reward 噪声 σ_noise 的具体来源——研究重心已从"怎么打分"转向"分能不能信"，降噪可以按病灶选药（待验证 · active）
- [[llm-as-a-judge-c05]] 评估策略与下游 Optimizer 有天然配对——选评估策略时就已经在选优化路线（待验证 · active）
- [[llm-as-a-judge-c06]] judge 的时延与知识边界决定其在实时链路中的位置——EOU 洗触发、judge 做决策；视频域新实例：物理合理性判官（待验证 · active）
- [[llm-as-a-judge-c07]] 左栏开放式生成没有 ground truth 只能靠 LLM judge——它是 RLHF 的推理时版本；右栏任务优先接程序化验证器，judge 退为兜底；typed 决策模型是同一判断层的另一种实现（待验证 · active）
- [[llm-as-a-judge-c08]] 机器偏好不等于可用——视频评审模型每批都能选出一条，包括人一条都不要的批次；它只看静帧，看不见脸的变形、听不到节拍、判断不了口型，重复换序也不增加样本（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[rubric-c03]] Rubric 是 judge 的配置而非 judge 本身——换 rubric 即得到不同评估器（待验证 · active）

**说明本页关联的 Claim**

- [[end-of-turn-detection]] `contrasts` 本页：[[llm-as-a-judge-c06]]
- 本页 `contrasts` [[end-of-turn-detection]]：[[llm-as-a-judge-c06]]
- 本页 `contrasts` [[system-one-model]]：[[llm-as-a-judge-c07]]
- 本页 `grounds` [[reward-design-three-inputs]]：[[llm-as-a-judge-c04]]
- [[rubric]] `constrains` 本页：[[rubric-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-08-03：概念篇 + 链路篇两篇成文，三层正交模型与 Judge Reliability 议题入库。ChatGPT 讨论中引用的 "RUBRIC-ARROW"、"C2" 两篇论文经核实不存在（幻觉引用），已替换为已核实论文（Survey 2411.15594 / 2411.16594 / 2412.05579 / 2507.21504 / MRRG 2607.01830）。
- 2026-09-28：注入 FinOps 系列 02 + Jev 文 Claim——judge 在两变量坐标里的定位（左栏唯一评估手段、右栏兜底）与 typed 决策模型的对照；Reliability 议题新增"自报置信度无训练目标约束"一条具体来源。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 5
- 2026-12-18：注入视频复测域实证一条（Media Generation 系列 05、06：机器偏好 ≠ 可用）。
- 2026-12-21：重复 Claim reward-design-three-inputs-c05 并入 [[llm-as-a-judge-c04]] 后删除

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

## 修改记录

- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[llm-as-a-judge]] `constrains` [[automatic-prompt-optimization]]｜—｜批准关系 [[llm-as-a-judge]] `constrains` [[automatic-prompt-optimization]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 aaeaaa62
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[llm-as-a-judge]] `constrains` [[video-model-test-plan]]｜—｜批准关系 [[llm-as-a-judge]] `constrains` [[video-model-test-plan]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 aaeaaa62
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[llm-as-a-judge]] `implements` [[generation-evaluation-separation]]｜—｜批准关系 [[llm-as-a-judge]] `implements` [[generation-evaluation-separation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 aaeaaa62
