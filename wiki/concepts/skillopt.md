---
title: "SkillOpt（文本空间 skill 优化器）"
created: "2026-07-01"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - skill-optimization
  - text-space-optimization
  - agent-skill
  - prompt-optimization
aliases:
  - "SkillOpt"
  - "文本空间优化器"
  - "Text-Space Optimizer"
  - "skill 训练"
related:
  - "[[advantage-function]]"
  - "[[agent-lightning]]"
  - "[[automatic-prompt-optimization]]"
  - "[[environment-agnostic]]"
  - "[[method-agnostic]]"
  - "[[reinforcement-learning]]"
  - "[[rejection-sampling-finetuning]]"
  - "[[skill-runtime]]"
---

# SkillOpt（文本空间 skill 优化器）

## 摘要

SkillOpt 把 **agent skill 当作 frozen agent 的可训练外部状态 `s`**（类比权重 θ），用"像训权重一样训 skill"的循环把一份 `best_skill.md`（300~2000 tokens）优化出来，部署时零额外模型调用。它的核心贡献不是发明文本优化，而是**第一次把 weight-space SGD 的可复现纪律完整搬进文本空间**：有界学习率（edit budget）、拒绝记忆（rejected-edit buffer）、慢权重（slow-update field）、learning-to-optimize（meta_skill）、validation 门控（严格改进才接受）。适用现实约束是——闭源前沿模型改不了权重、开源模型训练又贵，于是把"可训练性"转移到一段文本上。整个优化**冻结模型、纯 API 调用、不用 GPU**，两类模型分工：optimizer_model（贵、低频、写编辑）vs target_model（便宜、高频、跑 rollout）。它与 [[automatic-prompt-optimization]]（TextGrad/GEPA 家族）的分野在于：APO 优化的是一次性 prompt，SkillOpt 优化的是持久可复用的 skill artifact 且带整套优化器纪律。

## Claims

### Claim: SkillOpt 把 SGD 四大机件搬进文本空间——有界 LR / 拒绝记忆 / 慢权重 / meta-learning
- **ID**：skillopt-c01
- **来源**：[[2026-07-01-SkillOpt]]
- **首次出现**：2026-07-01
- **最近更新**：2026-07-01
- **置信度**：0.9
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：SkillOpt SGD 文本空间

> 四大机件逐一对标深度学习优化器：① **textual learning rate `L_t`**＝每步最多几条编辑（离散代理步长，不是 token 数/edit distance/语义距离），默认 4、cosine 衰减到 2；消融显示"有界 vs 无界"才是分水岭（有界预算 85~87，无界改写掉到 84.6），"要有界且界得适中"而非"越紧越好"。② **rejected-edit buffer**＝负样本记忆/动量，候选没过门则把被拒编辑追加进 buffer 供同 epoch 后续反射避坑，**epoch 末清空**（短命）。③ **slow-update field**＝慢权重/双时间尺度，epoch 末做纵向 diff 写进 skill 文档里 markup 围栏的受保护区，step 级快编辑改不动它，随成品出厂。④ **meta skill `m_meta`**＝learning-to-optimize，summarize"编辑模式本身"（哪类改法有效），prepend 到未来 optimizer prompt，**不出厂**。`m_meta` 改的是 optimizer 的 context 不是权重——optimizer 本身也冻结。

### Claim: 快慢两层循环 + 三个 split——step 级接受门用 D_sel，epoch 末诊断用 D_tr
- **ID**：skillopt-c02
- **来源**：[[2026-07-01-SkillOpt]]
- **首次出现**：2026-07-01
- **最近更新**：2026-07-01
- **置信度**：0.9
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：SkillOpt 快慢循环

> SkillOpt 是一快一慢两层嵌套循环。**快层（step）**：每步 propose ≤`L_t` 条编辑 → 在 held-out `D_sel` 过接受门 → 收/退。**慢层（epoch 末）**：在 `D_tr` 重采样上对比"上一版 skill vs 当前版 skill"做四分类纵向诊断（improvements/regressions/persistent failures/stable successes）→ 写 slow-field / meta → **该候选仍要过 `D_sel` 接受门**才落地。两个关键澄清：① 慢层读的是"快层的净结果"（新旧 skill 行为差），不是"快层的编辑过程"；② gate 在两层都有，慢层不是"绕过验证的特权写入"，而是"换个信息源再 propose 一次，纪律照旧"。三个 split：`D_tr`（跑 rollout/反射提编辑）、`D_sel`（held-out 接受门）、`D_test`（最终评测不参与优化）。

### Claim: 分数当"筛子"不当"梯度"——这才是 SkillOpt 与 RL 的真正分野
- **ID**：skillopt-c03
- **来源**：[[2026-07-01-SkillOpt]]
- **首次出现**：2026-07-01
- **最近更新**：2026-07-01
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：SkillOpt 筛子 梯度

> 常见误解是"SkillOpt 用 ground truth、RL 用 reward"——但 verifier↔judge 是评分手段的正交选择，不构成框架级分野（agent-lightning 的 calc_x 恰用 ground-truth 可验证 reward，SkillOpt 也把 reward-free/preference-driven gate 列为未来工作）。**真正的区别在"分数拿去干什么"**：SkillOpt 把分数当**选择/门控信号**（bundle 级比较是否严格超过当前，ties rejected，accept/reject 一份候选 skill），类比 model selection / early stopping；RL 把 reward 当**梯度信号**（算 advantage → PPO/GRPO 更新权重），类比反向传播。前者离散 accept/reject 改文本，后者连续参数更新——这才是两条路。这条也把 SkillOpt 归入**拒绝采样谱系**：与 [[rejection-sampling-finetuning]]（RAFT）同源"打分筛选、只留改进"，区别只是 RAFT 筛**样本**、SkillOpt 筛**编辑**；而"打分做梯度"的 RL 是另一族。

### Claim: 代码骨架 = environment-agnostic 的六阶段主循环，接新任务只写 EnvAdapter
- **ID**：skillopt-c04
- **来源**：[[SkillOpt系列01：源码篇]]
- **首次出现**：2026-07-01
- **最近更新**：2026-12-13
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-13 确认——依据：上游 [microsoft/SkillOpt](https://github.com/microsoft/SkillOpt) main（2026-12-13 实查）：`skillopt/engine/trainer.py` 的 `ReflACTTrainer.train()` 按 `[1/6 ROLLOUT]`…`[6/6 EVALUATE]` 六阶段编排，经 `skillopt.envs.base.EnvAdapter` 回调；EnvAdapter 抽象方法仍是 `build_train_env` / `build_eval_env` / `rollout` / `get_task_types`；`skillopt.model` 分 `chat_optimizer` 与 `chat_target`；关闭 gate 时 force-accept 只替换 current_skill，slow update 注释写明“best_skill must remain”。原文核对的是 fork，本轮是上游官方仓库，置信度 0.85→0.9

> `engine/trainer.py:ReflACTTrainer.train()` 是唯一"发动机"，编排六阶段流水线（ROLLOUT→REFLECT→AGGREGATE→SELECT→UPDATE→EVALUATE），但**不认识任何 benchmark**——所有 rollout/reflect/数据加载通过 `EnvAdapter` 接口回调。想接新任务不改 trainer，只写一个 adapter（`build_train_env`/`build_eval_env`/`rollout`/`get_task_types` 四个 abstract 方法）。这与 agent-lightning "method-agnostic + 换算法只换槽位"同构，区别是这里换的是 **environment** 不是 algorithm。两类模型两条独立后端通道：`chat_optimizer()`（REFLECT/AGGREGATE/SELECT/SLOW_UPDATE/META/REWRITE）走 optimizer_model；`chat_target()`（ROLLOUT/EVALUATE 的 sel-rollout）走 target_model。三大 memory 代码落点各异：rejected-buffer 活在内存变量、slow-update 嵌入 skill 文档围栏、meta_skill 存独立 JSON。⚠️ force-accept 模式下 slow_update 只改 `current_skill` 不改 `best_skill`，所以最终产物可能不含 slow_update 内容——除非经 gated 验证真涨了分。

### Claim: 冒烟配置只验证"管路通"不验证"效果"——sel 太小时真帮到也显示打平被拒
- **ID**：skillopt-c05
- **来源**：[[SkillOpt系列02：快速上手]]
- **首次出现**：2026-07-01
- **最近更新**：2026-11-07
- **置信度**：0.85
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：依据：vault 来源 Notes/SkillOpt 系列02 git log --since=2026-07-01 仅有 07-08 命令参数订正与 10-03 去行号，冒烟结论无修订

> SearchQA 单步干净冒烟跑（`--limit 8 --train_size 8 --num_epochs 1`，total_steps=1）：baseline `hard=0.5000`，STEP1 skill 从 104 字涨到 1891 字，却 EVALUATE **REJECT** `0.5000<=0.5000`（打平也拒），best 仍是初始 skill。逐条按 id 对齐 baseline 与 candidate 的 8 条 sel，发现 **8 条 hard 值全部一模一样**——1783 字新增对这批 sel 边际效果精确为零。三个叠加根因：① 编辑来自不相交的 train 8 条，泛化不到 sel 的错题；② 只跑 1 步（等于一次梯度更新）；③ sel=8 门太粗（分辨率 1/8=0.125 一档，微小改动跨不过 ties-rejected 门槛）。结论：`1 步 + 8 train + 8 sel` 三重太小，注定原地打平——它验证的是**管路通**（六段全跑/gate 严格/token 会花），不是**效果**。三味药缺一不可（更大 train + 更多 epoch/步 + 更大 sel），其中 **sel 太小最关键**——sel 不放大，就算真帮到了也照样显示打平被拒。此外印证：有界 LR（SELECT 恒 ≤budget）、接受门严格改进/ties-rejected、reflect 是耗时/token 主瓶颈（占 wall 的 60~73%）。

### Claim: APO 摆动 vs SkillOpt 稳定源自三层机制叠加——门控只是最后一道闸，且门控不消灭噪声只换其表现形式
- **ID**：skillopt-c06
- **来源**：[[SkillOpt系列03：提示词调优实战]]
- **首次出现**：2026-07-15
- **最近更新**：2026-11-07
- **置信度**：0.85
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：依据：Notes/SkillOpt 系列03 git log --since=2026-07-15 无内容修订，无更新实测矛盾

> 把两者的区别简化为"SkillOpt 多了门控"会低估它，准确拆法是三层机制叠加：① **搜索结构**——APO 是 beam search 并行候选整体重排，SkillOpt 是单谱系增量演进（永远只有一个 current skill）；② **编辑幅度**——APO 候选自由改写可整篇重写，SkillOpt 每步最多 `learning_rate` 条结构化 edit（cosine 衰减，信任域小步长）；③ **接受机制**——APO 轮内兄弟候选相对排序无在位者保护，SkillOpt 挑战者必须在 val 上不劣于 current（ties-rejected）否则回滚。因果链：APO 摆动的直接来源是"自由改写 + 相对重排"的组合（无继承性 + 每轮冠军重选，噪声一抖排名就翻）；SkillOpt 靠小步长保继承性、门控保单调性、step buffer 防重复踩坑三者**叠加**才压住摆动。两个 caveat：两者的"梯度"同源（LLM 读失败案例写 textual gradient），分岔在优化器动力学——APO 像并行随机搜索（探索强方差大），SkillOpt 像带信任域的 SGD（利用强方差小，需 slow update/meta 慢层补探索）；**门控不消灭噪声，只换其表现形式**——val 太小时 `2.8×σ/√n` 以内的比较照样是抛硬币，APO 的噪声表现为"prompt 摆动"，SkillOpt 的噪声表现为"错误的 accept/reject"。

### Claim: 机制稳 ≠ 效果赢——100 任务无污染配对对决：SkillOpt 增益未泛化（gate 过拟合 val）、APO 边缘胜出、任务天花板 soft ≤ +0.02
- **ID**：skillopt-c07
- **来源**：[[SkillOpt系列03：提示词调优实战]]
- **首次出现**：2026-07-15
- **最近更新**：2026-11-07
- **置信度**：0.85
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：依据：Notes/SkillOpt 系列03 git log --since=2026-07-15 无内容修订；同期 07-15 联合展望文章与之一致

> video2frames 三方对决（baseline / APO best / SkillOpt best），可比性三道保障：评分逐字节移植、同 target 同 judge、对两个优化器都无污染的 100 任务测试集。结果对 SkillOpt 不客气：soft 上 APO best 0.8056 > baseline 0.7879 > SkillOpt best 0.7846；配对差值 APO−SkillOpt +0.0210±0.0114（t=1.84, p≈0.07），SkillOpt−baseline −0.0033（持平）——旧 30 任务集上看到的 +0.008 是 **gate 对 val 的过拟合加噪声**（30 任务集单次 eval 方差 ±0.01–0.02 根本无法区分参赛者）。四条解读：① 门控保证的是"在 val 上不退步"，但 val 本身就是被反复优化的对象，不能替代 held-out 验证；② 全部差距在 judge_score，分类分量饱和 0.94–1.00 无梯度信号；③ `hard` 反而 baseline 最高（0.59）——调优把边缘任务压到阈下，又一个 hard 不适合做 gating 的实证；④ 保守机制（小步长+在位者保护）在提升空间本来就小（soft ≤ +0.02）的任务上，护住的可能只是 baseline 附近的小邻域——不摆动的代价是探索不足，APO 正因跳得远才摸到天花板。**机制选型要以任务的可提升空间和评估噪声为前提，而非无条件偏好"更稳"；移植优化器的完整闭环必须以无污染 held-out 配对对决收尾，否则"移植成功"只是管道意义上的成功。**

### Claim: SkillOpt × Dream-RSI 同构分工——procedural knowledge vs search behavior，真实 rollout vs 离线 replay
- **ID**：skillopt-c08
- **来源**：[[2026-09-22-Dream-RSI]]
- **首次出现**：2026-09-22
- **最近更新**：2026-09-25
- **置信度**：0.6
- **状态**：active

> 骨架同构：记 bad case→探索→修改→打分→保留；对象不同：SkillOpt 改 skill.md 文本（procedural knowledge），Dream-RSI 改 policy.py 调度代码（search behavior）；验证方式不同：held-out 真实 rollout vs 历史树离线 replay——对应 RL 的 exploitation vs exploration，两者可同时挂载互不冲突。"自我改进的瓶颈是改了之后敢不敢信"：validation gate 与 replay simulator 是同一命题的两种解法。启发：SkillOpt 历史 trajectory 里躺着"当时若用别的 skill 会怎样"的部分信息，哪些验证环节可借 replay 降成本值得探索。开放问题（两篇论文都未答）：双层优化的干涉——skill 变了之后，旧 discovery tree 的 replay 是否失效。（论文初读，置信度留低）

### Claim: best_skill.md 是 RSI"积累能力本身"这类资产的具体形态；bad-case 挖掘循环同构于 Jev 企业侧校准回流——优化对象从 skill 文本换成决策模型 + confidence + workflow 策略
- **ID**：skillopt-c09
- **来源**：[[FinOps系列02：数据飞轮与RSI]]、[[TypeSafe-Jev：可校准的决策原语]]
- **首次出现**：2026-09-26
- **最近更新**：2026-09-28
- **置信度**：0.65
- **状态**：active

> FinOps 系列 02：飞轮的资产是数据（需存储/治理/合规），RSI 的资产是一段几百到几千 token 的 skill 文本或一个搜索策略，用完数据即可丢——SkillOpt 的 `best_skill.md` 就是这种资产，这解释了为什么 RSI 比数据飞轮"轻"、时间常数可以小时计。Jev 文：企业校准决策模型的正确做法不是把全部历史塞进去训练，而是错误与分歧挖掘——从历史找 bad case（人工覆写、低置信却对、高置信却错）分送训练与校准，评估后影子部署，再从生产收新 bad case——与 SkillOpt / APO 的 bad-case mining 是同一个循环，只是优化对象不同；放到三层循环里这是中圈数据飞轮在决策模型上的具体形态（[[data-flywheel]]、[[confidence-calibration]]）。另一提醒（FLAN lesson）：skill 文本属"可能被模型换代清零"的中圈资产，要按此折旧。

### Claim: 三种记忆在代码里落点不同——拒绝编辑缓冲只活在变量里、每个 epoch 清空，慢更新字段写进 skill 文档本身，meta skill 存在优化器侧的独立文件；force-accept 模式下慢更新只改当前 skill，不一定进最终成品
- **ID**：skillopt-c10
- **来源**：[[SkillOpt系列01：源码篇]]
- **首次出现**：2026-07-01
- **最近更新**：2026-11-24
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验

> 拒绝编辑缓冲是内存里的列表，每次拒绝追加"失败模式、被拒的编辑、前后分数"，下一步反思时注入分析提示；epoch 边界故意清空，因为样本重排、skill 也变了，旧的失败模式可能失效。慢更新字段用一段注释围栏嵌在 skill 文档里，第二个 epoch 起按四类纵向对比（变好、变差、一直失败、一直成功）由优化模型重写，类比慢权重或 EMA。meta skill 是"怎么改得更好"的优化器经验，存独立 JSON，下一 epoch 加载后注入反思、聚合、选择三步的提示，不碰目标 skill，类比 Adam 的动量这类优化器状态。关键的工程事实：force-accept 模式下慢更新只改 current skill、不改 best skill，因为 best skill 必须是某个验证最优步的忠实快照，所以最终的 `best_skill.md` 可能不含慢层内容，除非它经过门控验证真的涨了分——这纠正了"慢层内容一定进成品"的直觉。

### Claim: 优化模型与目标模型是两条独立的后端通道——目标模型每条 rollout 都调、高频且便宜，优化模型每步只调几次但推理重，决定编辑质量；所以优化模型的档位要不低于目标模型
- **ID**：skillopt-c11
- **来源**：[[SkillOpt系列01：源码篇]]
- **首次出现**：2026-07-01
- **最近更新**：2026-11-24
- **置信度**：0.65
- **状态**：active
- **证据类型**：实测经验

> 优化模型负责反思、聚合、选择、慢更新、meta skill、改写和自主学习率这些阶段，统一走一个入口；目标模型负责 rollout 和评估，走另一个入口；两边各自按后端配置分发到不同厂商的 SDK，目标侧还支持把 coding agent 的执行当成后端。成本结构由此而来：rollout 次数多，用便宜模型；反思是瓶颈，用强模型。这和 APO 里"gradient model 写批评、edit model 改写"一样，是"谁来想、谁来做"的分工（见 [[automatic-prompt-optimization]]），也是 [[model-routing]]"昂贵模型判断、廉价模型执行"在优化循环里的实例。

## 冲突与演进

- 2026-11-24：/extract-knowledge 厚度补抽第二批：SkillOpt 系列 01 +2（三种记忆的代码落点与 force-accept 下慢层不一定进成品、优化与目标模型的分工）。
- 2026-07-01：从 SkillOpt 论文精读 + 源码拆解 + AML 实战三条线首次建页。论文提供机制原理（四大机件/三 split/快慢循环），源码篇提供 environment-agnostic 骨架与 memory 代码落点，实战篇提供"冒烟只测管路不测效果"的关键经验教训。
- 2026-07-16：从系列03 实战篇补充第一个真实客户任务（video2frames）的移植与实测证据——三层机制对比取代"门控唯一论"，100 任务无污染配对对决给出"机制稳 ≠ 效果赢"的一手辩证：SkillOpt 增益未泛化（gate 过拟合 val），保守机制在低天花板任务上探索不足。
- 2026-09-28：注入 FinOps 系列 02 + Jev 文 Claim——SkillOpt 资产在飞轮/RSI 坐标中的定位（能力资产、轻、可折旧）与 bad-case 循环的跨对象同构（skill 文本 ↔ 决策模型校准）。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3、待定 1、确认 3
- 2026-12-13：/loop-revalidate（Loop⑥）——确认 1（六阶段主循环与 EnvAdapter，上游 microsoft/SkillOpt 实查，0.85→0.9）

## 关联概念

- [[automatic-prompt-optimization]] — `contrasts` TextGrad/GEPA（APO 家族）优化一次性 prompt、无优化器纪律；SkillOpt 优化持久 skill artifact 且凑齐 validation gate/bounded LR/rejected buffer/slow-meta 四块无短板
- [[rejection-sampling-finetuning]] — `contrasts` 同属拒绝采样谱系"打分筛选、只留改进"，RAFT 筛**样本**、SkillOpt 筛**编辑**；validation-gated 接受 ≈ 选择族而非梯度族
- [[reinforcement-learning]] — `contrasts` SkillOpt 把分数当选择/门控信号（accept/reject 改文本），RL 把 reward 当梯度信号（advantage 更新权重）——离散筛选 vs 连续参数更新
- [[skill-runtime]] — `uses` skill 是"执行前塞进 agent context 的自然语言"，SkillOpt 优化的正是这层可复用外部状态
- [[agent-lightning]] — `contrasts` 权重级（policy/θ，需 GPU/可训练模型）vs 文本级（context/外部状态，冻结/可迁移）的互补层，可叠加（先 RL 练强原生能力，再用 SkillOpt 配可迁移 playbook）
- [[method-agnostic]] — `contrasts` environment-agnostic 是 method-agnostic 的环境侧孪生（换环境 vs 换算法）
- [[advantage-function]] — `contrasts` SkillOpt 把分数当离散门控信号（accept/reject），RL 把 advantage 当连续梯度信号——分数用法的两条路
- [[environment-agnostic]] — `implements` SkillOpt 的 EnvAdapter 契约（build_train_env/build_eval_env/rollout/get_task_types）是该设计原则的实现——trainer 不认识任何 benchmark，接新任务只写 adapter

## 来源日记

- [[2026-07-01-SkillOpt]] — 论文精读：四大机件、三 split、快慢两层循环、选择门 vs 梯度、与竞品"缺哪块"式对比
- [[SkillOpt系列01：源码篇]] — 8 包职责、六阶段代码映射、EnvAdapter 契约、三 memory 代码落点、optimizer/target 双通道
- [[SkillOpt系列02：快速上手]] — AML CPU + Azure OpenAI runbook、`--limit N --train_size N` 成对踩坑、冒烟只测管路的深挖
- [[SkillOpt系列03：提示词调优实战]] — 三层机制对比、真实客户任务移植、reward 双指标分工、静默 skip 事故、100 任务配对对决
- [[SkillOpt系列04：APO与SkillOpt联合展望]] — 探索/精修互补性、两段式管道、三个数算账判断式、reward v2 改良方案
- [[FinOps系列02：数据飞轮与RSI]] — best_skill.md 作 RSI 能力资产形态、资产折旧（2026-09-26）
- [[TypeSafe-Jev：可校准的决策原语]] — bad-case 挖掘循环与 SkillOpt/APO 同构（2026-09-27）
