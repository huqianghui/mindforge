---
title: "国产芯片侧的 co-design 实证——架构×硬件联合设计把国产加速器拉近 NVIDIA 水平；\"3 倍端到端\"与\"训练 1/9\"都要先还原口径"
id: ai-inference-asic-c06
tags:
  - wiki
  - claim
---

### Claim: 国产芯片侧的 co-design 实证——架构×硬件联合设计把国产加速器拉近 NVIDIA 水平；"3 倍端到端"与"训练 1/9"都要先还原口径
- **ID**：ai-inference-asic-c06
- **关于**：[[ai-inference-asic]]
- **来源**：[[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]]
- **首次出现**：2026-08-31
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-31｜支持｜[[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]]
  - 第三方文章｜2026-11-07｜支持｜[rits.shanghai.nyu.edu/ai/glm-5-3-flash-320b-multim](https://rits.shanghai.nyu.edu/ai/glm-5-3-flash-320b-multimodal-moe)
  - 第三方文章｜2026-11-07｜支持｜[orcarouter.ai/blog/ox-alpha-stealth-model-what-we-](https://www.orcarouter.ai/blog/ox-alpha-stealth-model-what-we-know)
- **复核**：2026-11-07 修订——依据：依据：NYU 摘要称 Z.ai 报告同硬件相对初始基线端到端 3 倍，每 token 成本接近主流 NVIDIA https://rits.shanghai.nyu.edu/ai/glm-5-3-flash-320b-multimodal-moe ；第三方 https://www.orcarouter.ai/blog/ox-alpha-stealth-model-what-we-know 称 Ox Alpha 约跑在 10 万张国产芯片上

> **修订说明（2026-11-07 修订）**：“数万张”改为“数万到约 10 万张（第三方口径，官方未给精确数）”；3 倍口径的读法确认；1/9 训练开销未查到官方来源，保持原文但标注待核
>
> 以下为原记录：
> GLM-5.3-Flash 以 Ox Alpha 身份匿名测试期间由**数万张国产加速器**承载真实流量——co-design 的国产侧实证：架构（混合注意力/量化友好设计）与硬件联合优化能把国产芯片的实际吞吐和每 token 成本拉到接近主流 NVIDIA GPU 水平。两组数字的正确读法（工作点读数法同族的口径澄清）：①"端到端性能提升 3 倍"是**相对相同硬件上的初始推理基线**（经专用引擎+量化+调度优化后），不是比其他模型快 3 倍、也不是任意第三方部署可复现；②"训练开销只有前代 1/9"不是单一技术带来的——激活参数约 1/3 × 训练 token 约 1/3 = 总 FLOPs 约 1/9，Muon/Gated Residual/N-gram 的作用是让模型在这么低的训练预算下仍保住能力；训练成本不进每次请求的边际成本，但以折旧和研发回收进入长期定价。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、第三方文章/支持、第三方文章/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cae85fa4
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 b5e0025e
