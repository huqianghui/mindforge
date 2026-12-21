---
title: "0.3.1 内置算法只有 APO + VERL，SFT 走自定义算法扩展点"
id: agent-lightning-c06
tags:
  - wiki
  - claim
---

### Claim: 0.3.1 内置算法只有 APO + VERL，SFT 走自定义算法扩展点
- **ID**：agent-lightning-c06
- **关于**：[[agent-lightning]]、[[automatic-prompt-optimization]]、[[verl]]
- **关于关系**：[[automatic-prompt-optimization]] `part-of` [[agent-lightning]]；[[agent-lightning]] `uses` [[verl]]
- **来源**：[[Agent-Lightning系列02：框架全景]]
- **首次出现**：2026-06-25
- **最近更新**：2026-11-07
- **置信度**：0.6
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 降级——依据：依据：Agent Lightning releases 与 README：https://github.com/microsoft/agent-lightning/releases；v1.0 README 仅提 Trainer 跑 verl，未列 APO；SFT 另有 Unsloth/Azure 示例
- **限定**：[[reinforcement-learning-c06]] — "VERL 是 agent-lightning 内置算法"只是 0.3.1 口径，v1.0 架构已改（冲突 #6）

> **现行结论（2026-11-07 降级）**：限定为 0.3.1 源码结论；v1.0 内置算法集合需重新核对（README 仅体现 verl）
>
> 以下为原记录：
> `algorithm/__init__.py` 仅 export 两个一等公民：APO（prompt）、VERL（RL 权重）。SFT **不是**内置算法类——它继承 `Algorithm` + 实现 `run()`，在 run 里用 `store.enqueue_rollout` 收集带 reward 轨迹、adapter 转 triplet、喂 Unsloth/Azure 微调（`examples/unsloth/sft_allinone.py`、`examples/azure/`）。这纠正了系列01 初版把 SFT 列为内置算法的说法。
