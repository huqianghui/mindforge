---
title: "0.3.1 观察到的两条独立 LLM 通路在 v1.0 中改由 API Gateway 统一代理模型请求"
id: verl-c07
tags:
  - wiki
  - claim
---

### Claim: 0.3.1 观察到的两条独立 LLM 通路在 v1.0 中改由 API Gateway 统一代理模型请求
- **ID**：verl-c07
- **关于**：[[verl]]
- **来源**：[[Agent-Lightning系列08：RL实战]]
- **首次出现**：2026-07-03
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-07-03｜支持｜[[Agent-Lightning系列08：RL实战]]｜步骤：A100 上跑 RL 训练，debug 请求走外部 OPENAI_BASE_URL，训练 rollout 走 VERL 内部推理服务
  - 官方文档｜2026-11-07｜支持｜[github.com/microsoft/agent-lightning（v1.0](https://github.com/microsoft/agent-lightning（v1.0)｜官方仓库
- **复核**：2026-11-07 修订——依据：依据：Agent Lightning v1.0 README：API Gateway 代理模型请求并捕获训练数据 https://github.com/microsoft/agent-lightning（v1.0 README 架构：Trainer 跑 verl+vLLM / API Gateway / Rollout Controller）

> **原论断**：训练期有两条独立 LLM 通路——debug 走外部 `OPENAI_BASE_URL`、训练走 store 注入的内部 vLLM
>
> **修订说明（2026-11-07 修订）**：注明为 0.3.1 观察；v1.0 改由 API Gateway 统一代理模型请求，两通路的区分需按新架构重述
>
> 以下为原记录：
> calc_x 跑通过程中"第 3 步（调外部 API）通、第 4 步（进训练）报 Cannot connect"的现象，根因是 agent-lightning + VERL 运行时存在两条物理隔离的 LLM 通路：① debug/开发态——Agent 直连外部 `OPENAI_BASE_URL`（如真实 OpenAI 或本地代理），验证 Agent 逻辑本身；② 训练态——rollout 用的是 VERL 内部拉起的 vLLM 实例，通过 store 的 `main_llm` resource 注入 Agent，Agent 此时应当读 store 提供的 endpoint 而非外部 API。两条通路的 base_url 来源不同，配置串了就表现为"逻辑跑得通但一进训练就连不上"。这印证了 [[method-agnostic]] 里 store 作为控制平面注入资源的物理基础——训练期的 LLM endpoint 不是 Agent 自己配的，是 store 下发的。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、官方文档/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4690b4e9
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 训练期有两条独立 LLM 通路——debug 走外部 `OPENAI_BASE…→0.3.1 观察到的两条独立 LLM 通路在 v1.0 中改由 API Gat…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 1d422d8f
