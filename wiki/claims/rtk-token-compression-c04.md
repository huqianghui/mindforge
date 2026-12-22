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
- **关于关系**：[[rtk-token-compression]] `contrasts` [[caveman-token-compression]]；[[caveman-token-compression]] `contrasts` [[rtk-token-compression]]
- **来源**：[[Caveman系列02：与RTK对比]]
- **首次出现**：2026-04-30
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：RTK 官方仓库 https://github.com/rtk-ai/rtk 称节省 60-90%（输入侧）；Caveman 官方仓库 https://github.com/juliusbrussee/caveman 压缩 output；作用于不同数据流。78% 为作者模拟值，未复核

> Caveman 压缩 output tokens（LLM 回复，-65%），RTK 压缩 input tokens（工具输出，-80%），两者作用于完全不同的数据流互不干扰。联合使用 30 分钟会话总节省 ~78%（130,900→28,586 tokens）。RTK 绝对节省量更大（命令输出占总量 ~90%），但纯对话场景仅 Caveman 有效。
