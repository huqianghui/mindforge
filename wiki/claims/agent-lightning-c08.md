---
title: "算法本质 = LLM 调用 + sorted，\"多 agent 协作\"是虚拟角色"
id: agent-lightning-c08
tags:
  - wiki
  - claim
---

### Claim: 算法本质 = LLM 调用 + sorted，"多 agent 协作"是虚拟角色
- **ID**：agent-lightning-c08
- **关于**：[[agent-lightning]]
- **来源**：[[Agent-Lightning系列04：APO源码剖析]]
- **首次出现**：2026-06-26
- **最近更新**：2026-12-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-13 确认——依据：[microsoft/agent-lightning `archive/agl` 分支 apo.py](https://github.com/microsoft/agent-lightning/blob/archive/agl/agentlightning/algorithm/apo/apo.py)（该分支 `__version__` 为 0.3.1）：critique 与 edit 都是对 `gradient_model` / `apply_edit_model` 的一次 LLM 调用，选优是 `sorted(candidates, key=score, reverse=True)[:beam_width]`，没有独立 agent 进程。本条描述的是 0.3.1 源码；v1.0 main 已无 `algorithm/apo` 目录（见同页「0.3.1 内置算法只有 APO + VERL」Claim）
- **支持**：[[rejection-sampling-finetuning-c02]] — 算法内核同为一行 sorted

> 逐行打开 `apo.py` 后戳破两个直觉误解：① APO 算法核心就是「LLM 调用 + `sorted`（按 reward 排序选优）」，没有神秘机制；② APO 内部的"多 agent 协作"（Judge/Critic/Editor/BeamSearch）是同一个 LLM 扮演的虚拟角色，不是多个独立 agent 进程。这与 [[rejection-sampling-finetuning]] 的「内核是 sorted」形成同构——APO 和 SFT 共享「采样 → 按 reward 排序 → 取优」的对称结构。
