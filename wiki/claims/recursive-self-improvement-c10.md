---
title: "同在 L3，研究方法与产品的分界是门控位置——研究方法上线前先在同批任务上与旧版本比较，产品先上线、靠使用中的投票评估"
id: recursive-self-improvement-c10
tags:
  - wiki
  - claim
---

### Claim: 同在 L3，研究方法与产品的分界是门控位置——研究方法上线前先在同批任务上与旧版本比较，产品先上线、靠使用中的投票评估
- **ID**：recursive-self-improvement-c10
- **关于**：[[recursive-self-improvement]]
- **来源**：[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]
- **首次出现**：2026-11-03
- **最近更新**：2026-11-04
- **置信度**：0.65
- **状态**：active

> SkillOpt（有界编辑 + 验证集门控，被拒编辑留作负面证据）、RRSI（编辑预算退火、噪声筛查、成本拒绝、剪枝）、Dream-RSI（历史探索树变成回放仿真器，候选离线打分胜者上线）都在上线前比较；Copilot Memory 的门控是使用时核对 citations + 投票阈值 + 过期，没有固定任务集、也没有可回放环境，只能把线上使用本身当评估——务实，但五个验证问题中"验证集是否参与学习""收益来自能力还是更多计算""有没有损害旧能力"答不上来。同叫 dreaming：Dream-RSI 在梦里评估候选（"在梦里挑"），Copilot 在梦里整理上下文、不评估改动（"在梦里写"）。补门的办法：合并 Dreaming 的 PR 前用 Agentic Workflows 对固定任务跑回归。`online-vs-offline-self-improvement-gate` 未单独建页（2026-11-04 HOLD）。
