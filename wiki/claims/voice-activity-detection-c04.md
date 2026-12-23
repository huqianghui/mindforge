---
title: "深度学习 VAD 分化为三条路径——Personal VAD / CNN+Attention / NAS-VAD"
id: voice-activity-detection-c04
tags:
  - wiki
  - claim
---

### Claim: 深度学习 VAD 分化为三条路径——Personal VAD / CNN+Attention / NAS-VAD
- **ID**：voice-activity-detection-c04
- **关于**：[[voice-activity-detection]]
- **来源**：[[2026-04-27-噪声环境下的VAD与语义端点检测|VAD 技术全景——从噪声环境论文到工业级语义端点检测]]
- **首次出现**：2026-04-27
- **最近更新**：2026-04-30
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-27｜支持｜[[2026-04-27-噪声环境下的VAD与语义端点检测|VAD 技术全景——从噪声环境论文到工业级语义端点检测]]
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：Personal VAD NAS-VAD 论文；论文数字不随产品变化

> Personal VAD（说话人条件化，约 13 万参数，三分类：非语音/目标/非目标）；CNN+Attention VAD（时频双重注意力，约 15 万参数即超越更大 CNN）；NAS-VAD（神经架构搜索，151K 参数，AUC 0.982，跨数据集泛化性强）。三者与云端 Semantic VAD 不是竞争关系而是互补的不同层次——声学 VAD 捕获语音帧，语义 VAD 调优切分时机。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4e70f9ac
