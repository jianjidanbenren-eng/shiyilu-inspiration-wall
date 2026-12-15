# 拾艺录 · 每日设计灵感墙

[打开灵感墙](https://jianjidanbenren-eng.github.io/shiyilu-inspiration-wall/) · [查看每日设计灵感库](https://docs.google.com/spreadsheets/d/1UTyOax-PXlEMWOb2vPI5wsPgSPchDcqwWyFd2SoRiC0/edit) · [项目拆解方法](skills/project-dissection/SKILL.md)

每天看两三个好项目，记下下一次做设计时能用的那一招。

## 怎么逛

- **找灵感**　从封面墙挑一张，或切到列表直接读「可复用启发」。搜索框可以组合多个词，例如 `3D 翻页`，也能按日期和域名找。筛选、搜索覆盖整张表。
- **读细节**　点卡片看亮点、启发和原项目。点左右箭头或按方向键沿当前结果翻阅，按 Esc 关闭。「复制启发」会带上项目名和出处。
- **留给下次**　点书签快速收藏，在详情中选择「灵感收藏」「待复用」「已落地」。收藏与浏览方式只保存在当前设备的这个浏览器里，清除网站数据会丢失。画板展示当前表格中能匹配的收藏。
- **换表或导出**　右上角的滑杆按钮打开设置。导出 JSON 包含当前数据源的全部有效条目，不含画板分组。刷新按钮可手动重新同步。

## 最近更新

<!-- RECENT_UPDATES_START -->
| 日期 | 同步收录内容 |
| ----- | ----- |
| 2026-12-15 | 收录 11 条（3D 工艺 / 设计系统 / 工作流 / 审美与排版 / 设计网站 / Vibe Coding）：[dmtrbrl/leafthrough](https://github.com/dmtrbrl/leafthrough)、[VoltAgent/awesome-design-md](https://github.com/voltagent/awesome-design-md)、[Playwright 1.59–1.62 + Argos 视觉回归](https://testdino.com/blog/ai-visual-regression-testing)、[Rain-dust/paper-vinyl](https://github.com/Rain-dust/paper-vinyl)、[msradam/lokta](https://github.com/msradam/lokta)、[juandinella/microinteractions.dev](https://github.com/juandinella/microinteractions.dev)、[Topinspo](https://topinspo.design)、[Denotes (Design Engineer Notes)](https://denotes.dev)、[Minimal Gallery](https://minimal.gallery/)、[Godly](https://godly.website/)、[animations.dev](https://animations.dev/) |
<!-- RECENT_UPDATES_END -->

## 数据怎样到达页面

[单页应用](index.html) 无需打包，不引入外部脚本或字体。外部采集任务负责选题、核对和写表。浏览器打开页面时请求一次 CSV，之后可手动刷新。新增项目无需修改 HTML。

| 字段 | 填写建议 |
| --- | --- |
| 日期 | 使用 `YYYY-MM-DD`。页面按日期倒序，同一天按表中顺序阅读。 |
| 分类 | 用固定名称，如「3D 工艺」或「设计系统」。 |
| 项目名 | 没有名称的行会跳过。 |
| 链接 | 使用完整的 HTTP(S) 原始链接。相同链接保留最新日期的条目，同日取最后一行的内容。无链接时按日期和名称识别。 |
| 一句话亮点 | 具体到能看见的动作、材质或设计选择。 |
| 可复用启发 | 写明下一次要试的做法和判断效果的方法。 |
| 封面图（可选） | 使用允许公开访问的 HTTPS 图片。缺图时显示本地生成的版画，GitHub 项目在详情中还会尝试载入仓库预览。 |

[定时工作流](.github/workflows/sync-readme.yml) 计划于北京时间每天 10:30 执行 [同步脚本](scripts/sync_readme.py)，用默认表格中最近 14 个有记录的日期更新上表。它不会采集项目或写入 Google 表格。缺列、无有效日期或标记异常时中止，保留旧表。

## 部署自己的版本

1. 创建包含前六个表头的 Google 表格，选择「文件 → 共享 → 发布到网络」，选择工作表和 CSV，复制公开只读链接。**不要在公开表格中写入敏感资料。**
2. 将 `index.html` 放在静态网站根目录。若使用 GitHub Pages，可选择 `main` 分支的根目录。打开部署地址，在设置里填入 CSV 链接。自定义地址需支持跨域读取。也可用 `?csv=` 加经 URL 编码的 HTTPS 地址临时预览。
3. 若要为所有访客替换默认表格，需同步修改 `index.html` 的默认地址、表格链接和 `scripts/sync_readme.py` 中的 CSV 地址，以及本页顶部的链接。浏览器里的切换只对自己生效。

每个数据源独立缓存。设置里的新地址成功读取后才会保存。断网时已打开的页面可继续使用，再次加载需要先能打开网页本身。无法同步时，同一地址优先显示上次缓存；默认表格无缓存时显示内置示例。升级后首次联网会重新建立分表缓存，原有收藏键和已保存的表格地址沿用。

## 本地检查

在项目根目录运行 `python3 -m http.server 8000`，打开 `http://localhost:8000/`。运行 `python3 -m unittest discover -s tests` 检查数据处理，无需读写线上表格。

## 许可

MIT License

