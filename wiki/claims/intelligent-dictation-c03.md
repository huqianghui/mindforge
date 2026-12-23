---
title: "底层 ASR 已\"够用\"，差异化在 L2-L6 上层"
id: intelligent-dictation-c03
tags:
  - wiki
  - claim
---

### Claim: 底层 ASR 已"够用"，差异化在 L2-L6 上层
- **ID**：intelligent-dictation-c03
- **关于**：[[intelligent-dictation]]
- **来源**：[[Typeless深度解析]]
- **首次出现**：2026-05-20
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 第三方文章｜2026-11-07｜支持｜[superwhisper.com/benchmarks/wispr-flow-raw](https://superwhisper.com/benchmarks/wispr-flow-raw)
  - 第三方文章｜2026-11-07｜支持｜[voicedash.ai/wispr-flow-vs-typeless](https://voicedash.ai/wispr-flow-vs-typeless)
  - 推断｜2026-05-20｜支持｜[[Typeless深度解析]]
- **复核**：2026-11-07 修订——依据：依据：第三方基准 https://superwhisper.com/benchmarks/wispr-flow-raw 显示不同数据集 WER 3.5%~8.7%；https://voicedash.ai/wispr-flow-vs-typeless 显示 Wispr 3.9% 而 Typeless 因重写约 20%；MLCommons 引述 Whisper 干净语音词准确率 97.93%（线索级）

> **修订说明（2026-11-07 修订）**：去掉“Whisper WER 7.6%”这种单一数字，改为 WER 随数据集在约 2%~9% 浮动，“底层够用”的判断保留
>
> 以下为原记录：
> Whisper 的 WER 已达 7.6%，差异化不在底层引擎而在上层产品能力。Typeless 不跟 Azure/Google 竞争 L1，而是站在 L1 之上专攻"最后一公里"。产品洞察：用户要的不是"准确的转录"，而是"不用打字就能产出好文本"。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 第三方文章/支持、第三方文章/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0239d8bc
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 8665fc72
