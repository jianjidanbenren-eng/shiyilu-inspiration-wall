# 拾艺录 · 每日设计灵感墙

从「每天看两三个真正有工艺感的好项目，再顺手沉淀进自己的设计流程里」的念头长出来。

一个轻量、安静的单页灵感陈列墙：每天自动筛选审美、3D 工艺、设计系统与防回归工作流方向的开源作品，写入云端表格，打开固定网址就能直接翻阅与收藏。

<p align="center">
<a href="https://jianjidanbenren-eng.github.io/shiyilu-inspiration-wall/">打开灵感墙</a> ·
<a href="https://docs.google.com/spreadsheets/d/1UTyOax-PXlEMWOb2vPI5wsPgSPchDcqwWyFd2SoRiC0/edit">查看数据源表格</a>
</p>

## 每天怎么收一份灵感

1. **自动筛选与去重**：每天上午 10:00 左右，定时任务先核对历史记录避免重复，再从 GitHub 与设计/工程社区挑选 2–3 个有真实品味或巧妙工程方法的项目。

2. **写入云端底表**：新条目按「日期、分类、项目名、链接、一句话亮点、可复用启发」六列追加进 Google 表格。

3. **打开网页即最新**：静态单页在浏览器里直接拉取表格的只读 CSV 导出并写入本地缓存；之后按分类筛选、搜索或点星收藏即可。

## 几个藏在里面的小巧思

* **壳数分离，部署一次就不用再碰**：页面本身是纯静态单文件 `index.html`，数据完全托管在 Google 表格里。网页只需要上传部署一次，之后每天上新不需要重新提交代码或触发构建。

* **零外部框架，离线也能翻**：内置轻量 CSV 解析器与 `localStorage` 本地缓存，不加载外部 JS/CSS 库，也不用 `iframe.srcdoc`。哪怕表格暂未公开或处于离线环境，页面也会自动回退到最近一次缓存。

* **只留可复用的启发，不囤空链接**：每条记录都会去掉营销腔和泛泛夸赞，直接落到「哪一条机制能复用到自己的设计或开发流程里」。

* **干净独立，随时可换皮**：页面排版克制、没有弹窗和焦虑红点，也不绑定某一种固定风格；CSS 变量全部集中在文件顶部，之后想换成极简黑白、瑞士网格或暗色阅读风都可以直接改。

## 系统架构

实线为主流程，虚线为手动配置或离线兜底路径：

```mermaid
flowchart LR
  A["每日 10:00 定时检索与去重"] --> B["Google Sheet（每日设计灵感库）"]
  B -->|"公开只读 CSV"| C["静态单页 index.html（GitHub Pages）"]
  C --> D["浏览器 localStorage 缓存与收藏"]
  E["手动粘贴自定义 CSV 链接"] -.-> C
  D -.->|"离线或未公开时回退"| C

```

## 最近更新

<!-- RECENT_UPDATES_START -->
| 日期 | 同步收录内容 |
| ----- | ----- |
| 2026-12-15 | 收录 11 条（Vibe Coding / 设计网站 / 工作流 / 审美与排版 / 3D 工艺 / 设计系统）：[animations.dev](https://animations.dev/)、[Godly](https://godly.website/)、[Minimal Gallery](https://minimal.gallery/)、[Denotes (Design Engineer Notes)](https://denotes.dev)、[Topinspo](https://topinspo.design)、[juandinella/microinteractions.dev](https://github.com/juandinella/microinteractions.dev)、[msradam/lokta](https://github.com/msradam/lokta)、[Rain-dust/paper-vinyl](https://github.com/Rain-dust/paper-vinyl)、[Playwright 1.59–1.62 + Argos 视觉回归](https://testdino.com/blog/ai-visual-regression-testing)、[VoltAgent/awesome-design-md](https://github.com/voltagent/awesome-design-md)、[dmtrbrl/leafthrough](https://github.com/dmtrbrl/leafthrough) |
<!-- RECENT_UPDATES_END -->

## 带走什么，从哪里开始

| 文件 / 资源 | 说明 | 
| ----- | ----- | 
| `index.html` | 单文件静态灵感墙网页，自带分类筛选、搜索、收藏、复制链接、JSON 备份与数据源设置抽屉。 | 
| `每日设计灵感库`（Google Sheet） | 6 列标准数据表（`日期`、`分类`、`项目名`、`链接`、`一句话亮点`、`可复用启发`），作为网页的实时只读数据源。 | 
| `skills/project-dissection/SKILL.md` | 四层项目与网站拆解 Agent Skill（骨架 / 皮囊 / 手感 / 机制），用于提炼交互词汇、反模式与可复用规则。 | 
| `README.md` | 项目手记、架构说明与自部署步骤。 | 

## 部署自己的灵感墙

仓库里的 `index.html` 开箱即用（内置初始样例数据），如果要接上自己的每日自动更新，需要完成两步外部配置：

1. **准备数据源表格**：新建一张 Google 表格，第一行按顺序写入 `日期、分类、项目名、链接、一句话亮点、可复用启发`（链接列保留完整原始 URL）。点击顶部菜单 `文件 → 共享 → 发布到网络`，选择工作表与 `逗号分隔值 (.csv)` 发布并复制链接（或将表格共享权限设为「知道链接的任何人可查看」）。

2. **托管静态页面**：Fork 本仓库或将 `index.html` 放入自己的公开仓库，在 `Settings → Pages` 中将 Branch 设为 `main` 与 `/ (root)` 保存（也可以把 `index.html` 直接拖进 Cloudflare Pages）。打开生成的网址后，点击右上角「数据源与部署」贴入自己的 CSV 链接保存即可。

> 说明：自动检索与定时写表依赖个人使用的 AI 定时任务或脚本；本仓库只包含纯静态前端页面与数据结构约定，不包含后端服务或凭证。

## 许可

本项目基于 [MIT License](LICENSE) 开源。