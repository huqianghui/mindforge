---
title: "Copilot 功能开关是企业、组织、个人账号、个人仓库四层叠加的生效值——\"Let organizations decide\"只说明组织有选择权，排查要从个人页面的生效值往上反推"
id: github-copilot-c06
tags:
  - wiki
  - claim
---

### Claim: Copilot 功能开关是企业、组织、个人账号、个人仓库四层叠加的生效值——"Let organizations decide"只说明组织有选择权，排查要从个人页面的生效值往上反推
- **ID**：github-copilot-c06
- **关于**：[[github-copilot]]
- **来源**：[[GitHub-Copilot系列03：Memory与Dreaming的分层配置]]
- **首次出现**：2026-11-06
- **最近更新**：2026-11-07
- **最近核实**：2026-11-06
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-11-06｜支持｜[[GitHub-Copilot系列03：Memory与Dreaming的分层配置]]｜步骤：Memory 列表为空时按 Features 页、Disabled 提示、企业 AI controls 逐层排查

> 以 Memory 与 Dreaming（公开预览）为例：企业在 AI controls 里定边界（Enabled everywhere 组织关不掉、Disabled everywhere 组织开不了、Let organizations decide 交给组织，首次选这项时组织默认关闭，但从全开改过来的保持开启）；组织在 Settings → Copilot → Policies 里选，并用 Memory 的 Repository access 圈定仓库；个人偏好永远越不过上级，上级放行也不替个人打开；个人拥有的仓库另有仓库级开关。同一用户从多个组织拿许可证时取最严格的设置。个人 Features 页上的盾牌 + Disabled 与提示文字只说明"上面有人没开"，不指明是哪一层、哪个组织；Memory 列表页的 No memories found 说明不了开关状态。实际排查中最常见的卡点在组织层——企业交给组织、个人又读不到组织策略页，只能请组织 owner 查看。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f00221ef
