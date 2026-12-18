# AGENTS.md

给任何接手这个仓库的助手看的说明。**跨对话不共享上下文**，所以所有约定、进度、发布方式都写在这里。开工前先读一遍，做完事记得回来更新「决策记录」。

## 用户是谁

电子信息类学生，学过信号处理、半导体器件、自动控制。正在**以赛代练学量子计算**（量子计算方向零基础起步）。对 C++、底层、硬件加速、FPGA 有兴趣。中文交流，讲东西要口语化、从零讲起、不跳步。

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

- **说明类文档**（计划、清单、路线）用中文。
- **知识卡片**：英文为主、中文短注（用户考试是英文），范式见 `技术知识/量子计算/Qubit 状态与 H 门.md`。
- 一主题一文件，文件名用中文；公式用 `$…$` / `$$…$$`；多用对照表；相关笔记用 `[[文件名]]` 链接。
- 新卡片要在相关卡片里挂上链接，不要孤立。

## 规则

1. **不要擅自往仓库加文档**，用户说改再改。
2. commit message 用英文短句，如 `Add card on CNOT and entanglement`。
3. 交付产物用 `present_files`，不要在回复正文里贴路径或链接。

## 当前主线：量子计算以赛代练

`技术知识/量子计算/` 下现有：

1. `量子计算比赛清单（由易到难）.md` —— 四档赛事 + 时间线
2. `以赛代练·第一步 刷题建立手感（12月–2月）.md` —— 十周计划，验收四条
3. `量子计算×FPGA：能力栈与最短路径.md` —— 量子侧 L1–L3 / FPGA 侧 F1–F3
4. `Qubit 状态与 H 门.md` —— 卡片
5. `H 门为什么长这样.md` —— 卡片

练习环境（只在这台云电脑上）：

- 目录 `/home/user/Doubao/chats/38461086196955650/quantum-practice/`
- `.venv` 里装了 PennyLane 0.45.1，`hello_bell.py` 跑出 `{00: 524, 11: 476}`
- 注意 0.45 的 API：shots 用 `@qml.set_shots(n)`，不要设在 device 上

进度：L1 概念层进行中。已讲透态矢、测量、H 门；**下一张卡是 CNOT 与纠缠**。

## 决策记录（新的往下加）

- 2026-12-18：目录「量子」改名「量子计算」。
- 2026-12-18：发布链路定为「重建 index.html → 提交 → 推送 GitHub → 发布 doubao 网页」，目标后续切换 GitHub Pages。
- 2026-12-18：用户要求把所有约定与进度写进本文件，换对话后可继续。
