---
title: "RTK 与 Caveman 完全互补，可同时启用覆盖全链路 token 优化"
id: rtk-token-compression-c04
tags:
  - wiki
  - claim
---

### Claim: RTK 与 Caveman 完全互补，可同时启用覆盖全链路 token 优化
- **ID**：rtk-token-compression-c04
- **关于**：[[rtk-token-compression]]、[[caveman-token-compression]]
- **关于关系**：[[caveman-token-compression]] `contrasts` [[rtk-token-compression]]
- **来源**：[[Caveman系列02：与RTK对比]]
- **首次出现**：2026-04-30
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/rtk-ai/rtk](https://github.com/rtk-ai/rtk)｜官方仓库
  - 官方文档｜2026-11-07｜支持｜[github.com/juliusbrussee/caveman](https://github.com/juliusbrussee/caveman)｜官方仓库
  - 推断｜2026-04-30｜支持｜[[Caveman系列02：与RTK对比]]
- **复核**：2026-11-07 确认——依据：RTK 官方仓库 https://github.com/rtk-ai/rtk 称节省 60-90%（输入侧）；Caveman 官方仓库 https://github.com/juliusbrussee/caveman 压缩 output；作用于不同数据流。78% 为作者模拟值，未复核

> Caveman 压缩 output tokens（LLM 回复，-65%），RTK 压缩 input tokens（工具输出，-80%），两者作用于完全不同的数据流互不干扰。联合使用 30 分钟会话总节省 ~78%（130,900→28,586 tokens）。RTK 绝对节省量更大（命令输出占总量 ~90%），但纯对话场景仅 Caveman 有效。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 46d7aa9b
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 rtk-token-compression `contrasts` cavem…→caveman-token-compression `contrasts` r…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 6312d17a
