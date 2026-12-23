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
- **最近核实**：2026-12-10
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-10｜支持｜[[AGC推理网关：托管边界与实测]]
  - 官方文档｜2026-12-10｜支持｜[Application Gateway for Containers - Inference gateway](https://learn.microsoft.com/en-us/azure/application-gateway/for-containers/inference-gateway)｜待确认：8KB 行为是文档写明还是本人实测
- **复核**：2026-12-13 待定——依据：Learn 公开页只写了"取不到模型名就拒绝"，8KB 窗口、400 状态码和 100KB 请求体的结果来自 AGC 团队 preview 阶段的边界测试，公开文档未列出；GA 前可能变化

> 读到模型名就不再往下读，体积变大没有带来性能下降。长 prompt 在前、`model` 在后的请求体会被拒，这在自己拼 JSON 的客户端里很容易出现。多个 InferencePool 服务不同模型时，BBR 按模型名分流到各自的 pool。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→待验证；置信度 0.6→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 795cf85e
