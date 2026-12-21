---
title: "能被发现不等于能被调用——Agent Card 只写\"怎么认证\"，能不能调要过被调用方 owner 的审批；撤销后卡片照样可见、调用被拒，不合格的 agent 根本不发卡片"
id: a2a-protocol-c09
tags:
  - wiki
  - claim
---

### Claim: 能被发现不等于能被调用——Agent Card 只写"怎么认证"，能不能调要过被调用方 owner 的审批；撤销后卡片照样可见、调用被拒，不合格的 agent 根本不发卡片
- **ID**：a2a-protocol-c09
- **关于**：[[a2a-protocol]]
- **来源**：[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-16
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 发现分三层：集群内直接查 Kubernetes API（`kubectl get agents -l team=a` 看完整定义，RBAC 管可见性，别的框架不认识 CRD）；跨框架用 A2A Agent Card，由 controller 从 CRD 生成、注册端点按 `/.well-known/agent-card.json` 发布，卡片只放对外信息（名字、描述、skills、入口、认证方式、版本，版本后带 revision 哈希让调用方看出变没变）；企业级同步到 agent 目录（本次未做）。卡片的 `securitySchemes` 声明要 Entra 签发的 Bearer JWT，真正能不能调走目标 owner 按源 agent 与动作的批准、每请求核对源会话身份、只允许一跳。注册端点只发布 Ready 的 agent，校验失败的返回 404。与本页"发现能力与授权能力必须分开"一致，是它的实现形态。PoC 只做到发现，卡片里的入口（agent 网关）未实现。
