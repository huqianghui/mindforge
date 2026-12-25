---
title: "左栏开放式生成没有 ground truth 只能靠 LLM judge——它是 RLHF 的推理时版本；右栏任务优先接程序化验证器，judge 退为兜底；typed 决策模型是同一判断层的另一种实现"
id: llm-as-a-judge-c07
tags:
  - wiki
  - claim
---

### Claim: 左栏开放式生成没有 ground truth 只能靠 LLM judge——它是 RLHF 的推理时版本；右栏任务优先接程序化验证器，judge 退为兜底；typed 决策模型是同一判断层的另一种实现
- **ID**：llm-as-a-judge-c07
- **关于**：[[llm-as-a-judge]]、[[system-one-model]]
- **关于关系**：[[llm-as-a-judge]] `contrasts` [[system-one-model]]
- **来源**：[[FinOps系列02：数据飞轮与RSI]]、[[TypeSafe-Jev：可校准的决策原语]]
- **首次出现**：2026-09-26
- **最近更新**：2026-09-28
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-26｜支持｜[[FinOps系列02：数据飞轮与RSI]]
  - 推断｜2026-09-26｜支持｜[[TypeSafe-Jev：可校准的决策原语]]

> 两变量坐标（[[cost-per-task]]）下：研究报告、代码风格、对话质量等左栏任务无 ground truth，评估只能是主观分——LLM-as-a-Judge 就是 RLHF learned reward model 在推理时的形态，覆盖面宽但可被投机、在离线回放里无法重新获得，因此难驱动 RL/RSI；右栏任务（报税 accept/reject、数据录入对源单据、QA 测试结果）有客观信号，评估应优先接 RLVR 式验证器，"客服回复是否得体"这类写不出验证器的才退回 judge。落地（FinOps 系列 03）：左栏桶 judge + 抽样人工校准，右栏桶每桶回答"写得出验证器吗、信号延迟多久"，答不出的暂不进优化阶梯 L2。另一维对照：judge 通过 LLM 生成文字做评估（有 rationale、可思维链、秒级、RLHF 训练的自报置信不与正确率对应），[[system-one-model]] 通过 typed decision 做判断（无理由、单次前向、校准是训练目标）——同一判断层的两种实现，DataCamp 的组合建议是 typed 决策做快速分类/路由层，困难 case 交 reasoning 模型。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 425b9bc5
- 2026-12-25 14:23｜/edge-claims｜关于 llm-as-a-judge→llm-as-a-judge、system-one-model；关于关系 （无）→llm-as-a-judge `contrasts` system-one-m…｜不变｜边 Claim 归位：typed 决策模型是同一判断层的另一种实现（2026-12-25 第三轮，用户确认准则）｜校验 d9a4769d
