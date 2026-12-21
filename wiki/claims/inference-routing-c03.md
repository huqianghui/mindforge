---
title: "AGC 的 BBR 只读请求体前 8KB——`model` 放在开头时 100KB 以上的请求体也能正常路由，放在 8KB 之后请求被丢弃，缺 `model` 返回 400；客户端构造请求要把 `model` 放在最前面"
id: inference-routing-c03
tags:
  - wiki
  - claim
---

### Claim: AGC 的 BBR 只读请求体前 8KB——`model` 放在开头时 100KB 以上的请求体也能正常路由，放在 8KB 之后请求被丢弃，缺 `model` 返回 400；客户端构造请求要把 `model` 放在最前面
- **ID**：inference-routing-c03
- **关于**：[[inference-routing]]
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-13
- **置信度**：0.6
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-13 待定——依据：Learn 公开页只写了"取不到模型名就拒绝"，8KB 窗口、400 状态码和 100KB 请求体的结果来自 AGC 团队 preview 阶段的边界测试，公开文档未列出；GA 前可能变化

> 读到模型名就不再往下读，体积变大没有带来性能下降。长 prompt 在前、`model` 在后的请求体会被拒，这在自己拼 JSON 的客户端里很容易出现。多个 InferencePool 服务不同模型时，BBR 按模型名分流到各自的 pool。
