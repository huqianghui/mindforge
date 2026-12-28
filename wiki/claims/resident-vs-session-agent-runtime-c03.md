---
title: "常驻实例的入口分三层且只对 owner 开放——Agent UI 对话、Terminal 直接操作环境、Desktop 看和接手浏览器；exec 被准入策略拒绝、Kata Pod 无法 port-forward，Terminal 是唯一正式 shell 入口"
id: resident-vs-session-agent-runtime-c03
tags:
  - wiki
  - claim
---

### Claim: 常驻实例的入口分三层且只对 owner 开放——Agent UI 对话、Terminal 直接操作环境、Desktop 看和接手浏览器；exec 被准入策略拒绝、Kata Pod 无法 port-forward，Terminal 是唯一正式 shell 入口
- **ID**：resident-vs-session-agent-runtime-c03
- **关于**：[[resident-vs-session-agent-runtime]]
- **来源**：[[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]]、[[AKS-Agent-Runtime系列12：常驻实例与会话调度]]
- **首次出现**：2026-11-17
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-17｜支持｜[[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]]
  - 推断｜2026-11-17｜支持｜[[AKS-Agent-Runtime系列12：常驻实例与会话调度]]
  - 官方文档｜2026-12-28｜支持｜[Dynamic Admission Control](https://kubernetes.io/docs/reference/access-authn-authz/extensible-admission-controllers/)｜准入规则的 operations 包含 CONNECT，exec 属于此类，可由准入策略拒绝
  - 官方文档｜2026-12-28｜支持｜[Kata Containers（Agent Sandbox）](https://agent-sandbox.sigs.k8s.io/docs/guides/kata_containers)｜gVisor / Kata 下直接 pod port-forward 不兼容，需经 Sandbox Router
  - 官方文档｜2026-12-28｜限定｜[Kata issue #1693](https://github.com/kata-containers/kata-containers/issues/1693)｜runtime-rs 在 l3forwarding 网络模型下有限支持 port-forward，并非所有 Kata 配置都不行
- **复核**：2026-12-28 修订——依据：[Dynamic Admission Control](https://kubernetes.io/docs/reference/access-authn-authz/extensible-admission-controllers/)、[Kata Containers（Agent Sandbox）](https://agent-sandbox.sigs.k8s.io/docs/guides/kata_containers)、[Kata issue #1693](https://github.com/kata-containers/kata-containers/issues/1693)

> 同一个 Pod 三个容器：harness 主容器、带浏览器的桌面边车、logger。ValidatingAdmissionPolicy 对实例 namespace 的 `pods/exec` 一律返回 false，集群里 `kubectl exec` 在准入阶段被拒；`port-forward` 连不上，因为 Kata Pod 的端口在虚拟机里、kubelet 在宿主侧找不到（在这套 Kata 配置下如此；社区文档对 gVisor / Kata 的建议是改走 Sandbox Router 类的入口）——平台管理员也没有别的路进这台机器。Terminal 是 ttyd 网页 shell，走独立入口路由，不经 exec；Desktop 是 noVNC 上的 Chrome，agent 经本机 CDP 操作，人可以替它过验证码或 MFA。三个入口都先过 Entra、再过 ingress 按路径的 owner 检查，管理员能看到所有 Agent 但进不去别人的工作区。两处代价：harness 界面密码就是实例的 API key（chart 和启动脚本都校验两者相同），拿到界面密码等于拿到 API 凭据；Desktop 的 Chrome 以 `--no-sandbox` 启动，隔离只靠 Kata 与 owner 检查。桌面和终端在 chart 里都能单独关掉。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 49346162
- 2026-12-28 15:39｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Dynamic Admission Co…；新增证据 官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：准入拒绝 exec（VAP/webhook 的 CONNECT 操作）与"Kata Pod 无法 port-forward"都核到；但官方 agent-sandbox 文档说 gVisor / Kata 直接 port-forward 不兼容，并给出 Sandbox Router 作为通用入口，可补一句以免"Terminal 是唯一入口"被读成技术必然。｜校验 e3d83448
