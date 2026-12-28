---
title: "出站的两种默认对应 agent 的两种用途——助手型公网默认放行加黑名单、风险在外传；执行者型默认拒绝加逐请求授权；要写企业资源就必须收进网关"
id: resident-vs-session-agent-runtime-c02
tags:
  - wiki
  - claim
---

### Claim: 出站的两种默认对应 agent 的两种用途——助手型公网默认放行加黑名单、风险在外传；执行者型默认拒绝加逐请求授权；要写企业资源就必须收进网关
- **ID**：resident-vs-session-agent-runtime-c02
- **关于**：[[resident-vs-session-agent-runtime]]
- **来源**：[[AKS-Agent-Runtime系列12：常驻实例与会话调度]]、[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
- **首次出现**：2026-11-16
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列12：常驻实例与会话调度]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
  - 官方文档｜2026-12-28｜限定｜[What is Azure Agent Grid?](https://learn.microsoft.com/en-us/azure/agent-grid/overview)｜托管方案把出站放行与否放在网关层按工作负载身份做 FQDN / URL / MCP 策略，思路与"执行者型收进网关"一致；仅为旁证，不验证具体黑名单配置
- **复核**：2026-12-28 确认——依据：[What is Azure Agent Grid?](https://learn.microsoft.com/en-us/azure/agent-grid/overview)
- **限定**：[[agent-runtime-c08]] — 执行者型会话默认拒绝加逐请求授权，"都没有"不适用于会话调度形态（对方已据此改主语，原为冲突 #9）

> 常驻实现渲染出的 NetworkPolicy 放行集群 DNS、Istio 控制面、AI 网关 4000 端口、一个内部地址，以及 `0.0.0.0/0` 减去三个私网段和 IMDS；AgentPolicy 网络部分只有三个黑名单加一个内网白名单，按域名拉黑靠 SNI、不解密 HTTPS、对 ECH 不保证。令牌不在 Pod 里，直接出站拿到的只是公开内容，所以风险在被提示注入后把内部工具拿到的东西发到公网，黑名单只能挡已知目的地，靠审计加事后处置。会话调度侧默认拒绝、只剩出站网关，每个请求核对"申请 ∩ 批准 ∩ 发布"。只读工具走 Broker、其余直接出站的组合只适合以读为主的助手。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 85e433ce
- 2026-12-28 15:39｜/revalidate｜最近更新 2026-11-29→2026-12-28；时效类别 产品与服务→实测经验；复核 （无）→2026-12-28 确认——依据：[What is Azure Agent …；新增证据 官方文档/限定｜状态 stale→active｜确认：这是对两个自建实现的配置与取舍的归纳（来自 PoC），外部没有可对照的官方原句；Kubernetes NetworkPolicy 与 Agent Grid 的官方文档与"按身份而非 IP 管出站、FQDN 过滤需检查 TLS"的思路相容，库内无后续推翻。｜校验 7866aff4
