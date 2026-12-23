---
title: "文本语义 EOU 有天花板但没有退役——音频原生是新增不是替换"
id: end-of-turn-detection-c01
tags:
  - wiki
  - claim
---

### Claim: 文本语义 EOU 有天花板但没有退役——音频原生是新增不是替换
- **ID**：end-of-turn-detection-c01
- **关于**：[[end-of-turn-detection]]
- **来源**：[[Voice-Live系列08：应答门控]]
- **首次出现**：2026-09-24
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-24｜支持｜[[Voice-Live系列08：应答门控]]

> 文本天花板三条（LiveKit 弃用自家文本模型的理由）：模型只能好到转写的程度、转写本身加延迟、转成文字丢掉时序和声学信号——"pizza." 和 "pizza, and…" 在停顿那一刻转写完全相同。但 GA 版 API 2026-04-10 三种 VAD 类型都保留 `end_of_utterance_detection` 字段，preview 是在旁边新增音频模型选项；Azure 与 LiveKit 的演进路线一致：先文本后音频，两代并存。外部谱系数据点：LiveKit Turn Detector v1.0 在 eot-bench 300ms 预算下误截断率 9.9%。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 dd4381fd
