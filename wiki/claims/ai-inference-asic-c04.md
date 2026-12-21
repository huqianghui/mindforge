---
title: "\"begin deploying\" ≠ 大规模量产——芯片交付十阶段的位置判断"
id: ai-inference-asic-c04
tags:
  - wiki
  - claim
---

### Claim: "begin deploying" ≠ 大规模量产——芯片交付十阶段的位置判断
- **ID**：ai-inference-asic-c04
- **关于**：[[ai-inference-asic]]
- **来源**：[[OpenAI-Jalapeño推理芯片解读]]
- **首次出现**：2026-08-26
- **最近更新**：2026-11-07
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：依据：OpenAI 官方稿 https://openai.com/index/openai-broadcom-jalapeno-inference-chip 与 NYU 摘要 https://rits.shanghai.nyu.edu/ai/openai-and-broadcom-unveil-jalapeno-a-custom-llm-inference-chip：2026-06-24 发布，初始部署目标为 2026 年底，OpenAI 称从初始设计到流片约九个月；Tom's Hardware 引 Hock Tan 称 2026 年起与 Microso

> **现行结论（2026-11-07 修订）**：勘误处需改：多个来源把“九个月”描述为初始设计到流片（tape-out），不止架构设计环节；“年底小批量初始部署”与官方一致，数 GW 爬坡口径仍无官方时间表，保留分层判断
>
> 以下为原记录：
> 已公布实机功耗与多模型 benchmark，说明至少完成 Tape-out → 样片点亮 → 初步软件适配，当前处于"生产认证 + 小批试部署"。分层判断：年底小批量内部部署可信（Broadcom 有为 TPU 预订台积电产能的先例）；立即替代大量 NVIDIA GPU 无证据（制程/良率/首批数量未披露）；数 GW 规模取决于多年爬坡（Hock Tan 口径：2026 底原型、2027 ramp、2028 上半年 full tilt）。同理勘误："九个月设计周期"指架构设计环节而非立项到样片全程；与 Sol API 降价是战略相关而非直接因果（首测公布时芯片不可能已承担 Sol 流量）。
