---
title: "路由判断层三选一：规则匹配做筛子、轻量 LLM 可推理可解释、typed 决策模型给校准过的分布——三者可叠不是二选一"
id: model-routing-c06
tags:
  - wiki
  - claim
---

### Claim: 路由判断层三选一：规则匹配做筛子、轻量 LLM 可推理可解释、typed 决策模型给校准过的分布——三者可叠不是二选一
- **ID**：model-routing-c06
- **关于**：[[model-routing]]、[[system-one-model]]
- **关于关系**：[[model-routing]] `uses` [[system-one-model]]
- **来源**：[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **置信度**：0.7
- **状态**：active

> 规则（关键词/正则/长度）零延迟零费用完全可解释，但读不懂上下文、候选写死、无把握程度、漏写即误判且不知道；轻量 LLM 路由器可读上下文可给理由可思维链、数据不出租户，但输出要解析校验可能越界、自报置信数未被训练成与正确率对应（RLHF）、自回归秒级、同家族排自家可能有偏；typed 决策模型（[[system-one-model]]）封闭分布构造上不越界、confidence 是训练目标、单次前向 0.2~0.5 秒、输入 $0.042/M 输出免费，但不给理由、不做复杂推理、近期文字发往第三方需评估数据边界。落法：硬约束（用户手选、部署存在、effort 支持、不透明历史不迁移）留给规则，规则筛完 Jev 在合法候选里选；仅在 Jev uncertain 且任务判 demanding 时才值得 LLM 读更长上下文二次判断（当前未实现）。方法层展开见 [[decision-policy-executor-split]]。
