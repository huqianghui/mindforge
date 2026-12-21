---
title: "冒烟配置只验证\"管路通\"不验证\"效果\"——sel 太小时真帮到也显示打平被拒"
id: skillopt-c05
tags:
  - wiki
  - claim
---

### Claim: 冒烟配置只验证"管路通"不验证"效果"——sel 太小时真帮到也显示打平被拒
- **ID**：skillopt-c05
- **关于**：[[skillopt]]
- **来源**：[[SkillOpt系列02：快速上手]]
- **首次出现**：2026-07-01
- **最近更新**：2026-11-07
- **置信度**：0.85
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：依据：vault 来源 Notes/SkillOpt 系列02 git log --since=2026-07-01 仅有 07-08 命令参数订正与 10-03 去行号，冒烟结论无修订

> SearchQA 单步干净冒烟跑（`--limit 8 --train_size 8 --num_epochs 1`，total_steps=1）：baseline `hard=0.5000`，STEP1 skill 从 104 字涨到 1891 字，却 EVALUATE **REJECT** `0.5000<=0.5000`（打平也拒），best 仍是初始 skill。逐条按 id 对齐 baseline 与 candidate 的 8 条 sel，发现 **8 条 hard 值全部一模一样**——1783 字新增对这批 sel 边际效果精确为零。三个叠加根因：① 编辑来自不相交的 train 8 条，泛化不到 sel 的错题；② 只跑 1 步（等于一次梯度更新）；③ sel=8 门太粗（分辨率 1/8=0.125 一档，微小改动跨不过 ties-rejected 门槛）。结论：`1 步 + 8 train + 8 sel` 三重太小，注定原地打平——它验证的是**管路通**（六段全跑/gate 严格/token 会花），不是**效果**。三味药缺一不可（更大 train + 更多 epoch/步 + 更大 sel），其中 **sel 太小最关键**——sel 不放大，就算真帮到了也照样显示打平被拒。此外印证：有界 LR（SELECT 恒 ≤budget）、接受门严格改进/ties-rejected、reflect 是耗时/token 主瓶颈（占 wall 的 60~73%）。
