---
title: "入站方向也有三道处理加一层网络策略，403、refused to connect、connection timeout 各对应一处——看报错就能定位卡在哪一道"
id: agent-sandbox-c23
tags:
  - wiki
  - claim
---

### Claim: 入站方向也有三道处理加一层网络策略，403、refused to connect、connection timeout 各对应一处——看报错就能定位卡在哪一道
- **ID**：agent-sandbox-c23
- **关于**：[[agent-sandbox]]
- **来源**：[[AKS-Agent-Runtime系列14：让PoC能交给别人部署]]
- **首次出现**：2026-11-21
- **最近更新**：2026-11-23
- **最近核实**：2026-11-21
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-21｜支持｜[[AKS-Agent-Runtime系列14：让PoC能交给别人部署]]｜步骤：入站三道处理各自被拒时分别观察到 403、refused to connect 与连接超时

> 常驻 runtime 的入口网关用一段脚本对所有路径做三道处理再转给后端：① Entra 登录与允许组检查；② owner 检查，把路径第一段当 agent 名，门户和 AI 网关控制台这类非 agent 路径必须在这一步之前放行，否则 `/ai-gateway` 被当成一个叫 ai-gateway 的 agent，返回"不是 owner"的 403；③ 安全响应头，默认禁止嵌入，被 iframe 嵌入的路径要改成只允许同源，否则浏览器显示 refused to connect。请求进了 agent 命名空间还有第四道：operator 按平台登记生成的 CiliumNetworkPolicy，入口网关只能连登记过的端口，登记漏了桌面 6080 时，路由存在却报 upstream connect error（connection timeout）。排查口诀：403 查 owner 检查有没有放行这条路径，refused to connect 查响应头，路由存在却超时查网络策略放行了哪些端口。会话型 runtime 有同类情况：OpenSandbox dashboard 调 lifecycle API 被 operator 自带的网络策略挡住（Snapshots 为空、详情页 i/o timeout，而走 Kubernetes API 的 Pools 页正常）；NetworkPolicy 是叠加生效的，补一条放行即可，不必改 operator 自带的那条，补丁要进部署脚本。与出站方向"卡住而不是泄露"那条同理：策略漏配的表现是超时，不是权限错误。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 fdfe7efe
