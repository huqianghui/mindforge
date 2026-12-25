---
title: "评测开始把 harness 当受控变量——同一个模型换通用 harness，成功率差十个点、成本差几倍；连评测适配层本身都能把成绩拉低一大截"
id: model-harness-codesign-c13
tags:
  - wiki
  - claim
---

### Claim: 评测开始把 harness 当受控变量——同一个模型换通用 harness，成功率差十个点、成本差几倍；连评测适配层本身都能把成绩拉低一大截
- **ID**：model-harness-codesign-c13
- **关于**：[[model-harness-codesign]]、[[agent-harness]]
- **关于关系**：[[model-harness-codesign]] `extends` [[agent-harness]]
- **来源**：[Claw-SWE-Bench: A Benchmark for Evaluating OpenClaw-style Agent Harnesses on Coding Tasks](https://arxiv.org/abs/2606.12344)（v2）、[harness-hub/Qwen3.8-27B-pi-adapted 模型卡](https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted)
- **首次出现**：2026-11-23
- **最近更新**：2026-11-23
- **最近核实**：2026-11-23
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 实验论文｜2026-11-23｜支持｜[Claw-SWE-Bench: A Benchmark for Evaluating OpenClaw-style Agent Harnesses on Coding Tasks](https://arxiv.org/abs/2606.12344)｜待确认是否读过全文
  - 第三方文章｜2026-11-23｜支持｜[harness-hub/Qwen3.8-27B-pi-adapted 模型卡](https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted)

> Claw-SWE-Bench 用 350 个真实 issue（8 种语言、43 个仓库）和一套统一的适配协议，把通用 harness 放在同样的提示、运行预算、工作区约定和补丁提取方式下比较；v2 是 7 个 harness × 3 个模型、每个配置跑三遍取平均（v1 只有 5 个 harness × 2 个模型、单次运行，引用时注意版本）。以 GLM 5.1 为例，Pass@1 从 GenericAgent 的 62.9% 到 Hermes Agent 的 73.1%，总成本从 86 美元到 525 美元；DeepSeek-V4.1-Flash 下 Hermes Agent 以 36 美元做到 81.7%。适配层的影响更大：同一个 GLM 5.1，裸适配器 Pass@1 只有 19.3%（69.1% 的补丁打不上），完整适配器是 71.2%。HF 上同期出现反方向的证据：针对 pi harness 用强化学习训的 LoRA，关掉思考时 Terminal-Bench 2.1 从 39.5% 到 55.8%、SWE-bench Pro 难题集从 39.2% 到 64.7%，但模型卡的数字全部在 pi harness 下测得，换 harness 是否保留收益没有给。两边合起来：模型和 harness 的成绩是成对的，单报一个模型的分数不说 harness，信息是残缺的。与 [[meta-harness]] 里"同一模型换一层 harness 排名可跳 28 位"一致。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 实验论文/支持、第三方文章/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8e86e345
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→model-harness-codesign `extends` agent-…｜不变｜边 Claim 归位：论断说明 [[model-harness-codesign]] `extends` [[agent-harness]]（2026-12-25 用户确认按预判写回）｜校验 ddec14b1
