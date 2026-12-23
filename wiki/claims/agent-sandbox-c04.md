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
- **最近更新**：2026-11-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]

> 集群没有策略引擎时，SandboxTemplate 渲染出的 NetworkPolicy 被静默忽略，隔离比以为的弱——建集群时就要选 Cilium / Calico / Azure NPM。即使生效，"任意地址的 443"仍让生成的代码能把数据 POST 到任何 HTTPS 站点；"只能访问模型端点和指定 API"需要 FQDN 策略（Cilium `toFQDNs`）或按域名放行的 egress 代理。同类陷阱：示例里用于区分用户的 `X-Owner` 请求头只是路由信息不是安全边界；router 示例默认 `ALLOW_UNAUTHENTICATED_ROUTER=true`，生产必须加鉴权。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6d43c223
