---
title: "验证 → 校准 → 后训练顺序不能反；bad-case 挖掘而非全量塞数据；企业自己的\"决策 + 结果\"标签可构造比前沿共识更好的 RLCD 信号"
id: confidence-calibration-c05
tags:
  - wiki
  - claim
---

### Claim: 验证 → 校准 → 后训练顺序不能反；bad-case 挖掘而非全量塞数据；企业自己的"决策 + 结果"标签可构造比前沿共识更好的 RLCD 信号
- **ID**：confidence-calibration-c05
- **关于**：[[confidence-calibration]]、[[data-flywheel]]
- **来源**：[[TypeSafe-Jev：可校准的决策原语]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **置信度**：0.65
- **状态**：active

> 三层次：Validation（验证 confidence 与实际正确率匹配，不改模型，先）→ Calibration（训一个小校准模型把 raw confidence 映射成真实业务概率，输入可含任务类型/客群/元数据，通常不改模型，再）→ Post-training（让模型学企业决策模式，改模型，最后；分领域 SFT / RLCD 式校准训练把过度自信的 0.95 压到与结果一致的 0.75 / 策略学习三种）。连"0.95 在我的业务里意味着什么"都没验证清楚就微调，会把问题藏起来。更聪明的做法是错误与分歧挖掘：从历史找 bad case（人工覆写、低置信却对、高置信却错）分送训练与校准，评估后影子部署，再从生产收新 bad case——与 [[skillopt]]、APO 的 bad-case mining 同一循环，优化对象从 skill 文本换成决策模型 + confidence + workflow 策略（[[data-flywheel]] 中圈在决策模型上的具体形态）。数据授权边界：TypeSafe 默认不用用户输入训练，"把历史数据给它就自动变聪明"不成立。反向判断：企业自己的"历史决策 + 最终结果"在标签质量与覆盖足够时，是比"前沿模型共识"更好的 RLCD 信号（参照物换成真实结果），若 System One 类模型进入垂直场景这可能是核心护城河，且属于拥有结果标签的企业而非模型供给方。（推论性判断，置信度中等）
