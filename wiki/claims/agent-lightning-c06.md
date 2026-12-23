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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/microsoft/agent-lightning/releases](https://github.com/microsoft/agent-lightning/releases)｜官方仓库
  - 推断｜2026-06-25｜支持｜[[Agent-Lightning系列02：框架全景]]
- **复核**：2026-11-07 降级——依据：依据：Agent Lightning releases 与 README：https://github.com/microsoft/agent-lightning/releases；v1.0 README 仅提 Trainer 跑 verl，未列 APO；SFT 另有 Unsloth/Azure 示例

> **修订说明（2026-11-07 降级）**：限定为 0.3.1 源码结论；v1.0 内置算法集合需重新核对（README 仅体现 verl）
>
> 以下为原记录：
> `algorithm/__init__.py` 仅 export 两个一等公民：APO（prompt）、VERL（RL 权重）。SFT **不是**内置算法类——它继承 `Algorithm` + 实现 `run()`，在 run 里用 `store.enqueue_rollout` 收集带 reward 轨迹、adapter 转 triplet、喂 Unsloth/Azure 微调（`examples/unsloth/sft_allinone.py`、`examples/azure/`）。这纠正了系列01 初版把 SFT 列为内置算法的说法。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.6→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 48f27d20
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 62b05b1a
