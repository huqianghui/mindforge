---
title: "账号身份与 model provider 要分开配置——Chrome Browser Use 访问远程网址前有一次以 ChatGPT 身份发起的站点预检，纯 API key / custom provider 模式下会在页面加载前失败；登录 ChatGPT 账号（Free 档即可）并保留 Azure OpenAI provider 后实测恢复"
id: computer-use-c18
tags:
  - wiki
  - claim
---

### Claim: 账号身份与 model provider 要分开配置——Chrome Browser Use 访问远程网址前有一次以 ChatGPT 身份发起的站点预检，纯 API key / custom provider 模式下会在页面加载前失败；登录 ChatGPT 账号（Free 档即可）并保留 Azure OpenAI provider 后实测恢复
- **ID**：computer-use-c18
- **关于**：[[computer-use]]
- **来源**：[[Computer-Use与Browser-Use系列09：三条执行路径对比]]
- **首次出现**：2026-10-13
- **最近更新**：2026-10-13
- **最近核实**：2026-10-13
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-10-13｜支持｜[[Computer-Use与Browser-Use系列09：三条执行路径对比]]｜步骤：Chrome Browser Use 中账号登录态与 model provider 分开配置后各自生效

> 官方仓库的一份用户报告指出，Chrome Browser Use 访问远程网址前会以 ChatGPT 身份请求一次 `site_status` 预检判断站点是否允许访问；Codex Desktop 处于 API key / custom provider 模式时拿不到可用 token，在首个浏览器操作（如命名会话）就报 `Codex auth token is unavailable`。本例处理：在 Desktop 登录 ChatGPT 账号（Free 档），provider 保持 Azure OpenAI，重启后账号菜单同时显示账号、Free 档与 Azure OpenAI；随后命名会话、列标签页、接管用户页读标题与 URL、提取渲染文本、导航 example.com 全部成功。职责三分：站点预检用 ChatGPT 账号、模型推理与计费用 Azure OpenAI、目标网站登录态用 Chrome Profile 的 Cookie/SSO。这是"断供框架治理层"（隐藏调用跟 provider 走）的同族现象：**harness 里还有不走模型 provider 的隐藏身份依赖**，接第三方 provider 时要盘点的不只是模型调用，还有身份调用。证据边界：未隔离具体生效的改动、未抓取身份检查与预检网络链路、未独立核验模型请求目的地，不宜推广为所有 custom provider 环境的通用修复；Windows 侧另有用户报告的不同处理方式。

## 修改记录

- 2026-12-23 11:48｜迁移（第 4 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.65→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cf90b7be
