---
title: "DCC 域实证——Computer Use 适合做\"眼睛\"不适合做\"手\"，批量制作交给应用 API"
id: computer-use-c13
tags:
  - wiki
  - claim
---

### Claim: DCC 域实证——Computer Use 适合做"眼睛"不适合做"手"，批量制作交给应用 API
- **ID**：computer-use-c13
- **关于**：[[computer-use]]
- **来源**：[[Blender系列02：操作入口与官方MCP安装]]、[[Blender系列03：虎式坦克实战]]
- **首次出现**：2026-09-07
- **最近更新**：2026-11-24
- **置信度**：0.75（实测三故障 + 后台路径独立验证）
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-24 确认——依据：[[Blender系列02：操作入口与官方MCP安装]]、[[Blender系列03：虎式坦克实战]] 09-12 后只改过标题，库内没有推翻"Computer Use 做眼睛、批量交给 bpy API"的后续实测

> Blender 实战给"UI 层天然残缺"补上桌面 DCC 域的实测注脚。三入口分工：**bpy Python API** 做批量建模/改参数/设关键帧/渲染（一次脚本执行完成大量重复操作），**Computer Use** 只做"眼睛"（查看窗口实际状态、打开文件），**MCP** 把 API 路径接到"正在打开的场景"（保留选中对象与编辑状态）。Computer Use 窗口操作实测接连三故障：`noWindowsAvailable`（-10005）、用户粘贴操作冲突、dmg 安装镜像未推出导致两处应用共享同一 bundle identifier（`org.blenderfoundation.blender`）而窗口定位歧义——改完整应用路径可读状态但并非全部操作恢复。关键的归因纪律：**故障只影响桌面界面操作，后台脚本生成与渲染独立验证成功，不能从 UI 故障推断模型生成失败**。UI 不可靠时切数据层/API 层的补位实例：扩展安装绕过 GUI，走 Blender 后台接口 `bpy.ops.extensions.package_install_files` 完成。GUI 操作易受窗口焦点、用户并发操作、安装状态干扰——与浏览器域"能点不等于应该点"、"DOM 虚拟化真解在数据层"同构。
