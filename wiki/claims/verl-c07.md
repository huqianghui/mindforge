---
title: "训练期有两条独立 LLM 通路——debug 走外部 `OPENAI_BASE_URL`、训练走 store 注入的内部 vLLM"
id: verl-c07
tags:
  - wiki
  - claim
---

### Claim: 训练期有两条独立 LLM 通路——debug 走外部 `OPENAI_BASE_URL`、训练走 store 注入的内部 vLLM
- **ID**：verl-c07
- **关于**：[[verl]]
- **来源**：[[Agent-Lightning系列08：RL实战]]
- **首次出现**：2026-07-03
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 修订——依据：依据：Agent Lightning v1.0 README：API Gateway 代理模型请求并捕获训练数据 https://github.com/microsoft/agent-lightning（v1.0 README 架构：Trainer 跑 verl+vLLM / API Gateway / Rollout Controller）

> **现行结论（2026-11-07 修订）**：注明为 0.3.1 观察；v1.0 改由 API Gateway 统一代理模型请求，两通路的区分需按新架构重述
>
> 以下为原记录：
> calc_x 跑通过程中"第 3 步（调外部 API）通、第 4 步（进训练）报 Cannot connect"的现象，根因是 agent-lightning + VERL 运行时存在两条物理隔离的 LLM 通路：① debug/开发态——Agent 直连外部 `OPENAI_BASE_URL`（如真实 OpenAI 或本地代理），验证 Agent 逻辑本身；② 训练态——rollout 用的是 VERL 内部拉起的 vLLM 实例，通过 store 的 `main_llm` resource 注入 Agent，Agent 此时应当读 store 提供的 endpoint 而非外部 API。两条通路的 base_url 来源不同，配置串了就表现为"逻辑跑得通但一进训练就连不上"。这印证了 [[method-agnostic]] 里 store 作为控制平面注入资源的物理基础——训练期的 LLM endpoint 不是 Agent 自己配的，是 store 下发的。
