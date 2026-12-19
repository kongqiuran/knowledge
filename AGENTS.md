# AGENTS.md

给任何接手这个仓库的助手看的说明。**跨对话不共享上下文**，所以所有约定、进度、发布方式都写在这里。开工前先读一遍，做完事记得回来更新「决策记录」。

## 这个仓库是什么

个人技术笔记。Markdown 源文件 → 建成一个单文件网页 `index.html`（自包含，内置 marked + MathJax，不需要联网渲染）。

```
knowledge/
├── index.html            # 产物，勿手改
├── .site/build.py        # 构建脚本（含 marked.min.js、mathjax-tex-svg.js）
├── 技术知识/             # 信号处理 / 半导体器件 / 自动控制原理 / 量子计算
├── 今日的 Idea/
└── To do/
```

## 标准动作（每次改笔记都走一遍）

1. 新建或修改 `.md`
2. `cd /home/user/knowledge && python3 .site/build.py`
3. `git add -A && git commit -m "<英文短句>" && git push origin main`
4. 发布到网页版（Pages 未开启时）：`cd /home/user/knowledge && lark-cli apps +deploy --file-path ./index.html --app-id app_17m6vhe7yzg`，然后 `lark-cli apps +release-get --app-id … --release-id …` 轮询到 `status=finished`，用 `present_files` 交付 `online_url`，**正文里不要贴链接**

## 发布信息

| 项 | 值 |
| --- | --- |
| GitHub 远程 | `git@github.com:kongqiuran/knowledge.git` |
| 认证方式 | SSH 部署密钥已配置，可直接 push（无 API token、`gh` 未登录） |
| GitHub Pages | **截至 2026-12-18 未开启**；用户打算切到 Pages（main / root），开启后只需 push，不再走 doubao.link |
| doubao-html 应用 | `app_17m6vhe7yzg`（应用名 knowledge），过渡方案 |
| 应用网页地址 | `https://jcnzq0ydx6b2.doubao.link/app/app_17m6vhe7yzg` |

## 写作约定

- **交流风格**：中文、口语化、不跳步；对方说没听懂就拆得更细，别重复同样的话。
- **说明类文档**（计划、清单、路线）用中文。
- **知识卡片**：英文为主、中文短注（用户考试是英文），范式见 `技术知识/量子计算/Qubit 状态与 H 门.md`。
- 一主题一文件，文件名用中文；公式用 `$…$` / `$$…$$`；多用对照表；相关笔记用 `[[文件名]]` 链接。
- 新卡片要在相关卡片里挂上链接，不要孤立。

## 规则

1. **不要擅自往仓库加文档**，用户说改再改。
2. commit message 用英文短句，如 `Add card on CNOT and entanglement`。
3. 交付产物用 `present_files`，不要在回复正文里贴路径或链接。

## 决策记录（新的往下加，不记用户画像和当前进度）

- 2026-12-18：目录「量子」改名「量子计算」。
- 2026-12-18：发布链路定为「重建 index.html → 提交 → 推送 GitHub → 发布 doubao 网页」，目标后续切换 GitHub Pages。
- 2026-12-18：用户要求把所有约定与进度写进本文件，换对话后可继续。
- 2026-12-18：删掉「用户是谁」「当前主线」两节；仓库只留约定、流程和决策记录，不追踪用户画像与当前进度（用户常换主题）。
- 2026-12-19：建「自动控制原理」第一张卡片 —— 整体框架（`技术知识/自动控制原理/自动控制原理整体框架.md`），后续按主线拆细分卡片并在这里挂 `[[...]]` 链接。
- 2026-12-19：目录排序改为按最近修改时间倒序：文档取最后一次 git 提交时间（未提交改动取文件 mtime），文件夹取内部最新文档的时间；改过的文档和它所在的文件夹自动排到最上面。
- 2026-12-19：修公式乱码——渲染前先用占位符把数学公式（`$$…$$`、`\[…\]`、`\(…\)`、`$…$`）摘出来，marked 解析完再还原并交给 MathJax；公式在 Markdown 里用 `$…$` / `$$…$$` 即可，不必改写法。
- 2026-12-19：新增「时域、频域与根轨迹三种方法」卡片，和「自动控制原理整体框架」互相挂链。
- 2026-12-19：新增「TSGSHS：T(s)、G(s)、H(s)三个传递函数」卡片（TSGSHS = T(s)·G(s)·H(s) 的读音首字母）。同一批改动修了窄屏排版：宽公式改 aligned 分行；显示公式超出宽时按容器宽度缩小；表格外包一层可横向滑动的容器。
- 2026-12-19：新增「拉普拉斯、z 变换与傅里叶变换」卡片，和「自动控制原理整体框架」「TSGSHS」互相挂链。
