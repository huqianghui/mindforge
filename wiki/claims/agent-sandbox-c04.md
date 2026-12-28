---
title: "出站控制有两处静默失效——CNI 不支持时 NetworkPolicy 被忽略不报错；NetworkPolicy 只认 IP 与端口，放行 443 等于放行任意 HTTPS"
id: agent-sandbox-c04
tags:
  - wiki
  - claim
---

### Claim: 出站控制有两处静默失效——CNI 不支持时 NetworkPolicy 被忽略不报错；NetworkPolicy 只认 IP 与端口，放行 443 等于放行任意 HTTPS
- **ID**：agent-sandbox-c04
- **关于**：[[agent-sandbox]]
- **来源**：[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
- **首次出现**：2026-11-02
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
  - 官方文档｜2026-12-28｜支持｜[Network Policies | Kubernetes](https://kubernetes.io/docs/concepts/services-networking/network-policies/)｜"Creating a NetworkPolicy resource without a controller that implements it will have no effect."
  - 官方文档｜2026-12-28｜限定｜[Secure traffic between pods with network policies in AKS](https://learn.microsoft.com/en-us/azure/aks/use-network-policies)｜Linux 节点上的 Azure NPM 2028-09-30 终止支持，新部署推荐 Azure CNI Powered by Cilium
  - 官方文档｜2026-12-28｜限定｜[agent-sandbox API 文档](https://github.com/kubernetes-sigs/agent-sandbox/blob/main/docs/api.md)｜SandboxTemplate 现默认 Managed 网络策略：入口只允许 router，出口只放公网、挡内网与元数据服务
  - 官方文档｜2026-12-28｜限定｜[kata-aks 示例 README](https://github.com/kubernetes-sigs/agent-sandbox/blob/main/examples/kata-aks/README.md)｜示例 router 自己设 ALLOW_UNAUTHENTICATED_ROUTER=true，且标为"Demo-only"；X-Owner 只是路由用的请求头
- **复核**：2026-12-28 修订——依据：[Network Policies | Kubernetes](https://kubernetes.io/docs/concepts/services-networking/network-policies/)、[Secure traffic between pods with network policies in AKS](https://learn.microsoft.com/en-us/azure/aks/use-network-policies)、[agent-sandbox API 文档](https://github.com/kubernetes-sigs/agent-sandbox/blob/main/docs/api.md)

> 集群没有策略引擎时，SandboxTemplate 默认渲染出的受控 NetworkPolicy（入口只放 router、出口只放公网）被静默忽略，隔离比以为的弱——建集群时就要选 Cilium / Calico（Azure NPM 的 Linux 支持 2028-09-30 终止，新集群不再选它）。即使生效，"任意地址的 443"仍让生成的代码能把数据 POST 到任何 HTTPS 站点；"只能访问模型端点和指定 API"需要 FQDN 策略（Cilium `toFQDNs`）或按域名放行的 egress 代理。同类陷阱：示例里用于区分用户的 `X-Owner` 请求头只是路由信息不是安全边界；kata-aks 示例的 router 清单设置了 `ALLOW_UNAUTHENTICATED_ROUTER=true`（官方标注仅用于演示；router 自带清单默认是 false，未配令牌会拒绝启动），生产必须加鉴权。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6d43c223
- 2026-12-28 16:18｜/revalidate｜最近更新 2026-11-04→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Network Policies | K…；新增证据 官方文档/支持、官方文档/限定、官方文档/限定、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：两处失效的判断仍成立（Kubernetes 官方仍写"没有控制器则 NetworkPolicy 无效"，FQDN 过滤需 Cilium 等扩展）；但 Azure NPM 已宣布 2028-09-30 终止支持，不应再作推荐选项；agent-sandbox 现在默认带受控 NetworkPolicy，示例 router 的默认值也要更正。｜校验 6957de1f
