---
title: "judge 的时延与知识边界决定其在实时链路中的位置——EOU 洗触发、judge 做决策；视频域新实例：物理合理性判官"
id: llm-as-a-judge-c06
tags:
  - wiki
  - claim
---

### Claim: judge 的时延与知识边界决定其在实时链路中的位置——EOU 洗触发、judge 做决策；视频域新实例：物理合理性判官
- **ID**：llm-as-a-judge-c06
- **关于**：[[llm-as-a-judge]]、[[end-of-turn-detection]]
- **关于关系**：[[end-of-turn-detection]] `contrasts` [[llm-as-a-judge]]
- **来源**：[[Voice-Live系列08：应答门控]]、[[世界模型系列05：像素路线与Cosmos]]
- **首次出现**：2026-09-24
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-24｜支持｜[[Voice-Live系列08：应答门控]]
  - 推断｜2026-09-24｜支持｜[[世界模型系列05：像素路线与Cosmos]]

> 语音轮次场景给 judge 定位补上时延/知识两条边界：LLM 做 end-of-turn 判断是错位（每次停顿都等一次几百 ms 往返、且读不到语调）；EOU 小模型做任务完成判断不可能（不知道题目）——正确叠法是 EOU 洗干净 `speech_stopped` 触发、LLM judge 决定接下来干什么：**judge 不该放在 Speech 层实时路径上**。judge 输出结构化 JSON（complete/partial/off-topic）并与 speaker 分离，是追问可控的结构前提。另一域新实例：Cosmos Reason 在 WFM 合成数据管线里当物理合理性判官（生成→过滤→再入库，"否则是用幻觉污染训练集"）——视频域的 Rule/Metric 之外首个物理常识 judge 样本。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e846a4c2
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 llm-as-a-judge `contrasts` end-of-turn-…→end-of-turn-detection `contrasts` llm-a…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 0d3a5f25
