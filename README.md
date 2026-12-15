# 拾艺录 · 每日设计灵感墙

[打开灵感墙](https://jianjidanbenren-eng.github.io/shiyilu-inspiration-wall/) · [查看每日设计灵感库](https://docs.google.com/spreadsheets/d/1UTyOax-PXlEMWOb2vPI5wsPgSPchDcqwWyFd2SoRiC0/edit) · [项目拆解方法](skills/project-dissection/SKILL.md)

从一张卡片出发，试一个细节，记下想带回自己作品里的做法。

## 用翻页卡做第一次练习

1. 打开「探索」，在 leafthrough 卡片上点「试翻页」。左右拖动纸页，或用进度滑杆停在三分之一处。
2. 先把弯度降到零，再调回 50°。观察纸页外沿的位置和书脊。这里用等长纸条投影演示弯曲，参数仅用于练习。
3. 选「带进手记」，写下目标作品与只想借的一点。点「复制给 AI」会带上出处、参数和你的要求。「记入画板」会保留原分组，首次记录默认放入「待复用」。
4. 做出小样后，写下实际效果。要把它标为「已落地」，请手动选择对应分组。

## 每张卡可以做什么

| 条目 | 练习 |
| --- | --- |
| leafthrough | 拖动纸页，改变弯度 |
| awesome-design-md | 让两张卡共享标题、圆角、墨色，复制自选的 DESIGN.md |
| Playwright + Argos | 在基准、改后、差异标红三个视图间切换，试位置、颜色与缺图 |
| paper-vinyl | 让落针触发纸景展开，在时间线上调接触点 |
| lokta | 给纸和印分别指定颜色 |
| microinteractions.dev | 逐帧查看收藏动作的填色与回弹 |
| Topinspo | 用红尺区分内边距、条目间距、圆角 |
| Denotes | 逐项去掉渐变、阴影和角标 |
| Minimal Gallery | 在黑白图文页上找合适的页边距与行高 |
| Godly | 对照红日连续移动和跳切的区别 |
| animations.dev | 用三种曲线落印，可慢放 |

视觉回归示例在浏览器本地生成两幅同尺寸画面，比较实际 RGB 像素，任何通道有变化都计入差异。它不启动 Playwright，也不向 Argos 发送数据。

## 怎么逛

- **找灵感**　「探索」展示具体项目，输入关键词时跨项目和参考站搜索。详情中的标签可跳转到同类灵感。也可以搜自己写过的手记。「参考站」按使用阶段筛选。「我的画板」保留项目和参考站的收藏。
- **拆解和试做**　点卡片看拆解与验收问题，展开「原始摘记与启发」查看表格原文。每张卡只展示对应练习，翻到下一张可继续试。翻页、排版、配色和落印还提供「感觉不对？从现象找改法」。练习为本站独立编写的示意，数值可调，和原项目的源码参数无关。
- **记录与导出**　手记在当前浏览器按条目链接自动保存，清除网站数据会丢失。同步表格不会上传手记。画板仅展示当前表格能匹配的收藏。「导出手记」把画板当前筛选的全部条目、分组与记录下载为 Markdown，未加入画板的草稿不在其中。取消收藏保留草稿。设置里的 JSON 仅导出当前数据源的有效条目。
- **键盘**　方向键切换详情，编辑文本、调整滑杆时保留原生键盘操作。Esc 关闭详情。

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

### 可选补充列

继续沿用原工作表和六个必填列。可按表头增加「元素标签」「核心机制」「验收方法」「适用阶段」，不依赖列序。标签可用空格、逗号或井号分隔。参考站才填「适用阶段」，例如「初稿自检」。现有六个项目与五个参考站由页面按链接补充练习、标签与阶段，表格中填写的机制、验收方法和阶段优先。未配练习的新链接直接提供「记一笔」，保留拆解与手记。旧版保存的其他练习会标作「旧版练习」，不会替代当前卡片的专属练习。README 同步仍只读取原先的条目字段。

## 部署自己的版本

1. 创建包含前六个表头的 Google 表格，选择「文件 → 共享 → 发布到网络」，选择工作表和 CSV，复制公开只读链接。**不要在公开表格中写入敏感资料。**
2. 将 `index.html` 放在静态网站根目录。若使用 GitHub Pages，可选择 `main` 分支的根目录。打开部署地址，在设置里填入 CSV 链接。自定义地址需支持跨域读取。也可用 `?csv=` 加经 URL 编码的 HTTPS 地址临时预览。
3. 若要为所有访客替换默认表格，需同步修改 `index.html` 的默认地址、表格链接和 `scripts/sync_readme.py` 中的 CSV 地址，以及本页顶部的链接。浏览器里的切换只对自己生效。

每个数据源独立缓存。设置里的新地址成功读取后才会保存。断网时已打开的页面可继续使用，再次加载需要先能打开网页本身。无法同步时，同一地址优先显示上次缓存；默认表格无缓存时显示内置示例。升级后首次联网会重新建立分表缓存，原有收藏键和已保存的表格地址沿用。

## 本地检查

在项目根目录运行 `python3 -m http.server 8000`，打开 `http://localhost:8000/`。运行 `python3 -m unittest discover -s tests` 检查数据处理，无需读写线上表格。

## 许可

MIT License

