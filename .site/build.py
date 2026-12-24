# -*- coding: utf-8 -*-
"""把仓库里的 Markdown 文档打包成一个单文件网页 index.html。

用法： python .site/build.py
新增或修改文档后重新运行一次即可更新网页。
"""
from pathlib import Path
import json
import os
import subprocess

REPO = Path(__file__).resolve().parent.parent
SITE = Path(__file__).resolve().parent
OUT = REPO / "index.html"
MARKED = (SITE / "marked.min.js").read_text(encoding="utf-8")
MATHJAX = (SITE / "mathjax-tex-svg.js").read_text(encoding="utf-8")
SKIP_DIRS = {".git", ".site", "node_modules"}


def git_meta():
    """每个路径最后一次被提交的时间；以及工作区里未提交改动的路径。"""
    last_commit = {}
    try:
        out = subprocess.check_output(
            ["git", "-C", str(REPO), "-c", "core.quotepath=false",
             "log", "--name-only", "--format=@@%ct"],
            text=True, encoding="utf-8", errors="replace")
        cur = None
        for line in out.splitlines():
            line = line.strip()
            if line.startswith("@@"):
                cur = int(line[2:])
            elif line and cur is not None and line not in last_commit:
                # git log 从新到旧，第一次遇到某个路径就是它最近一次提交
                last_commit[line] = cur
    except Exception:
        pass
    dirty = set()
    try:
        st = subprocess.check_output(
            ["git", "-C", str(REPO), "-c", "core.quotepath=false",
             "status", "--porcelain"],
            text=True, encoding="utf-8", errors="replace")
        for line in st.splitlines():
            if len(line) > 3:
                p = line[3:].strip().strip('"')
                if " -> " in p:
                    p = p.split(" -> ")[-1]
                dirty.add(p)
    except Exception:
        pass
    return last_commit, dirty


LAST_COMMIT, DIRTY = git_meta()


def modified_time(p: Path):
    """最近修改时间：已提交的取最后一次 git 提交时间，工作区有未提交改动则取文件 mtime。"""
    rel = p.relative_to(REPO).as_posix()
    t = LAST_COMMIT.get(rel, 0)
    if rel in DIRTY or rel not in LAST_COMMIT:
        try:
            t = max(t, os.path.getmtime(p))
        except OSError:
            pass
    return t


def collect(folder: Path):
    items = []
    entries = [p for p in folder.iterdir()
               if not p.name.startswith(".") and p.name not in ("index.html", "AGENTS.md", "README.md")]
    for p in entries:
        if p.is_dir():
            if p.name in SKIP_DIRS:
                continue
            children = collect(p)
            t = max((c["_t"] for c in children), default=0)
            items.append({"type": "folder", "name": p.name, "children": children, "_t": t})
        elif p.suffix.lower() in (".md", ".markdown", ".txt"):
            items.append({
                "type": "doc",
                "name": p.name,
                "path": p.relative_to(REPO).as_posix(),
                "content": p.read_text(encoding="utf-8-sig"),
                "_t": modified_time(p),
            })
    # 文档按最近修改时间倒序（刚改过的排最前）；文件夹按内部最新修改时间倒序
    items.sort(key=lambda x: (-x["_t"], 0 if x["type"] == "folder" else 1, x["name"].lower()))
    return items


data = collect(REPO)
data_json = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")

TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>知识库</title>
<style>
  :root {
    --bg: #f6f5f1;
    --panel: #ffffff;
    --ink: #1f2328;
    --muted: #6b7280;
    --line: #e6e3da;
    --accent: #0f766e;
    --accent-soft: #e6f2f0;
    --code-bg: #f1f0ec;
  }
  * { box-sizing: border-box; }
  html, body { height: 100%; }
  body {
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Noto Sans SC", sans-serif;
    font-size: 16px;
    line-height: 1.75;
  }
  .layout { display: flex; min-height: 100vh; }

  /* -------- 侧栏：文件夹与文档 -------- */
  .sidebar {
    width: 290px;
    flex-shrink: 0;
    background: var(--panel);
    border-right: 1px solid var(--line);
    padding: 22px 14px 30px;
    position: sticky;
    top: 0;
    height: 100vh;
    overflow-y: auto;
  }
  .brand { padding: 0 10px 14px; }
  .brand h1 { margin: 0; font-size: 19px; letter-spacing: .5px; }
  .brand p { margin: 4px 0 0; font-size: 12.5px; color: var(--muted); }
  .search {
    width: 100%;
    padding: 8px 11px;
    margin: 6px 0 14px;
    border: 1px solid var(--line);
    border-radius: 8px;
    font-size: 13.5px;
    outline: none;
    background: var(--bg);
    color: var(--ink);
  }
  .search:focus { border-color: var(--accent); background: #fff; }
  .tree { font-size: 14.5px; }
  .folder-head {
    display: flex; align-items: center; gap: 6px;
    width: 100%;
    padding: 6px 8px;
    border: none; background: none;
    cursor: pointer;
    border-radius: 7px;
    color: var(--ink);
    font: inherit;
    font-weight: 600;
    text-align: left;
  }
  .folder-head:hover { background: var(--bg); }
  .folder-head .chevron {
    display: inline-block; width: 12px; font-size: 10px; color: var(--muted);
    transition: transform .15s ease; transform: rotate(90deg);
  }
  .folder.collapsed > .folder-head .chevron { transform: rotate(0deg); }
  .folder.collapsed > .folder-children { display: none; }
  .folder-children { margin-left: 14px; padding-left: 8px; border-left: 1px dashed var(--line); }
  .doc-item {
    display: block;
    width: 100%;
    padding: 5px 9px;
    margin: 1px 0;
    border: none; background: none;
    border-radius: 7px;
    font: inherit;
    font-size: 14px;
    color: var(--ink);
    text-align: left;
    cursor: pointer;
    text-decoration: none;
    overflow-wrap: break-word;
    word-break: normal;
  }
  .doc-item:hover { background: var(--bg); }
  .doc-item.active { background: var(--accent-soft); color: var(--accent); font-weight: 600; }
  .empty-tag { padding: 4px 9px; font-size: 12.5px; color: #9ca3af; }
  .hidden { display: none !important; }

  /* -------- 右侧：渲染区 -------- */
  .main { flex: 1; min-width: 0; padding: 26px 6vw 60px; }
  .crumb {
    max-width: 860px; margin: 0 auto 14px;
    font-size: 13px; color: var(--muted);
    display: flex; align-items: center; gap: 8px;
  }
  .menu-btn {
    display: none;
    border: 1px solid var(--line); background: var(--panel);
    border-radius: 8px; padding: 4px 10px; cursor: pointer; font-size: 14px;
  }
  .menu-fab { display: none; }
  @media (max-width: 800px) {
    .menu-fab {
      display: flex; align-items: center; justify-content: center;
      position: fixed; right: 18px; bottom: 104px; z-index: 18;
      width: 54px; height: 54px; border-radius: 50%;
      border: none; background: var(--accent); color: #fff;
      font-size: 22px; line-height: 1; cursor: pointer;
      box-shadow: 0 4px 14px rgba(15, 118, 110, .35);
      -webkit-tap-highlight-color: transparent;
    }
    .menu-fab:active { transform: scale(.95); }
  }
  .article {
    max-width: 860px; margin: 0 auto;
    background: var(--panel);
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 38px 48px 46px;
    box-shadow: 0 1px 2px rgba(0,0,0,.03);
    overflow-wrap: break-word;
    word-break: normal;
  }
  .article h1, .article h2, .article h3, .article h4 {
    line-height: 1.4;
    margin: 1.5em 0 .55em;
    font-weight: 700;
  }
  .article h1 { font-size: 1.85em; margin-top: 0; padding-bottom: .3em; border-bottom: 1px solid var(--line); }
  .article h2 { font-size: 1.4em; padding-bottom: .25em; border-bottom: 1px solid var(--line); }
  .article h3 { font-size: 1.16em; }
  .article p { margin: .75em 0; }
  .article ul, .article ol { padding-left: 1.5em; margin: .6em 0; }
  .article li { margin: .3em 0; }
  .article code {
    background: var(--code-bg);
    padding: .15em .4em;
    border-radius: 5px;
    font-family: ui-monospace, SFMono-Regular, Consolas, "Courier New", monospace;
    font-size: .9em;
  }
  .article pre {
    background: var(--code-bg);
    padding: 15px 17px;
    border-radius: 10px;
    overflow-x: auto;
    line-height: 1.6;
    font-size: .88em;
  }
  .article pre code { background: none; padding: 0; font-size: inherit; }
  .article blockquote {
    margin: .9em 0; padding: .3em 1em;
    border-left: 3px solid var(--accent);
    background: var(--accent-soft);
    border-radius: 0 8px 8px 0;
    color: #374151;
  }
  .article table { border-collapse: collapse; width: 100%; margin: 1em 0; font-size: .95em; }
  .table-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; max-width: 100%; }
  .article th, .article td { border: 1px solid var(--line); padding: 8px 11px; text-align: left; vertical-align: top; }
  .article th { background: var(--bg); font-weight: 600; }
  .article hr { border: none; border-top: 1px solid var(--line); margin: 1.6em 0; }
  .article a { color: var(--accent); }
  .article img { max-width: 100%; }
  .article sub { font-size: .72em; line-height: 0; }
  .article > svg { max-width: 100%; height: auto; display: block; margin: 16px 0; }
  .article mjx-container svg { display: inline; margin: 0; max-width: none; }
  .article mjx-container:not([display="true"]) { display: inline-block; overflow-wrap: normal; word-break: normal; white-space: nowrap; }
  .article mjx-container[display="true"] { overflow-x: auto; overflow-y: hidden; max-width: 100%; }
  .article mjx-container[display="true"] > svg { max-width: 100%; height: auto; }
  .article mjx-container { max-width: 100%; }
  .article .backlinks {
    margin-top: 42px; padding-top: 18px;
    border-top: 1px solid var(--line);
  }
  .article .backlinks h2 { font-size: 1.15em; border: none; margin: 0 0 .4em; }
  .article .backlinks ul { margin: 0; }
  .welcome { text-align: center; padding: 60px 10px; color: var(--muted); }
  .welcome h2 { color: var(--ink); margin: 0 0 8px; font-size: 22px; }
  .welcome p { margin: 0; font-size: 14px; }

  .overlay { position: fixed; inset: 0; background: rgba(0,0,0,.35); z-index: 20; display: none; }
  @media (max-width: 800px) {
    .sidebar {
      position: fixed; left: 0; top: 0; z-index: 30;
      transform: translateX(-100%);
      transition: transform .2s ease;
      box-shadow: 2px 0 14px rgba(0,0,0,.08);
      width: 272px;
    }
    .sidebar.open { transform: translateX(0); }
    .overlay.show { display: block; }
    .menu-btn { display: inline-block; }
    .main { padding: 16px 4vw 44px; }
    .article { padding: 22px 18px 30px; border-radius: 12px; }
  }
</style>
</head>
<body>
<div class="layout">
  <aside class="sidebar" id="sidebar">
    <div class="brand">
      <h1>知识库</h1>
      <p>文件夹与文档</p>
    </div>
    <input class="search" id="search" type="search" placeholder="搜索文档…" autocomplete="off">
    <div class="tree" id="tree"></div>
  </aside>
  <div class="overlay" id="overlay"></div>

  <main class="main">
    <div class="crumb">
      <button class="menu-btn" id="menuBtn" type="button">☰ 目录</button>
      <span id="crumbText"></span>
    </div>
    <article class="article" id="article"></article>
  </main>
</div>
<button class="menu-fab" id="menuFab" type="button" aria-label="打开目录" title="目录">☰</button>

<script>
window.MathJax = {
  tex: { inlineMath: [['$', '$'], ['\\(', '\\)']], displayMath: [['$$', '$$'], ['\\[', '\\]']], processEscapes: true },
  svg: { fontCache: 'global' },
  options: { skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'] }
};
</script>
<script>__MATHJAX__</script>
<script>__MARKED__</script>
<script>
const TREE = __DATA__;
const byPath = {};
(function indexTree(nodes) {
  nodes.forEach(n => {
    if (n.type === 'doc') byPath[n.path] = n;
    else indexTree(n.children);
  });
})(TREE);

// 标题 -> 路径，用于解析 [[双链]]
const titleToPath = {};
Object.values(byPath).forEach(d => {
  const t = d.name.replace(/\.(md|markdown|txt)$/i, '');
  if (!titleToPath[t]) titleToPath[t] = d.path;
});
function resolveLink(target) {
  target = target.trim();
  if (byPath[target]) return target;
  return titleToPath[target] || null;
}
function docLink(path) {
  return '#/' + path.split('/').map(encodeURIComponent).join('/');
}
// 反向链接：谁引用了这篇
const backlinks = {};
Object.values(byPath).forEach(d => {
  const seen = new Set();
  const re = /\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]/g;
  let m;
  while ((m = re.exec(d.content)) !== null) {
    const target = resolveLink(m[1]);
    if (target && target !== d.path && !seen.has(target)) {
      seen.add(target);
      (backlinks[target] = backlinks[target] || []).push(d.path);
    }
  }
});

const treeEl = document.getElementById('tree');
const articleEl = document.getElementById('article');
const crumbEl = document.getElementById('crumbText');
const searchEl = document.getElementById('search');
const sidebar = document.getElementById('sidebar');
const overlay = document.getElementById('overlay');
document.getElementById('menuBtn').addEventListener('click', () => {
  sidebar.classList.add('open'); overlay.classList.add('show');
});
document.getElementById('menuFab').addEventListener('click', () => {
  sidebar.classList.add('open'); overlay.classList.add('show');
});
overlay.addEventListener('click', () => {
  sidebar.classList.remove('open'); overlay.classList.remove('show');
});

function countDocs(nodes) {
  return nodes.reduce((s, n) => s + (n.type === 'doc' ? 1 : countDocs(n.children)), 0);
}

function renderTree(nodes, container, query) {
  container.innerHTML = '';
  nodes.forEach(node => {
    if (node.type === 'doc') {
      const matched = !query || node.name.toLowerCase().includes(query);
      if (!matched) return;
      const a = document.createElement('a');
      a.className = 'doc-item';
      a.href = '#/' + node.path.split('/').map(encodeURIComponent).join('/');
      a.textContent = node.name;
      a.dataset.path = node.path;
      container.appendChild(a);
    } else {
      const folder = document.createElement('div');
      folder.className = 'folder';
      const head = document.createElement('button');
      head.type = 'button';
      head.className = 'folder-head';
      head.innerHTML = '<span class="chevron">▶</span><span class="fname"></span>';
      head.querySelector('.fname').textContent = node.name + '  ' + countDocs(node.children);
      head.addEventListener('click', () => folder.classList.toggle('collapsed'));
      const children = document.createElement('div');
      children.className = 'folder-children';
      renderTree(node.children, children, query);
      if (!children.children.length) {
        if (query) return;
        const empty = document.createElement('div');
        empty.className = 'empty-tag';
        empty.textContent = '（空）';
        children.appendChild(empty);
      }
      folder.appendChild(head);
      folder.appendChild(children);
      container.appendChild(folder);
    }
  });
}

function showWelcome() {
  crumbEl.textContent = '';
  articleEl.innerHTML = '<div class="welcome"><h2>知识库</h2><p>从左侧选一篇文档开始阅读</p></div>';
  document.querySelectorAll('.doc-item.active').forEach(el => el.classList.remove('active'));
  document.title = '知识库';
}

// 把公式从 Markdown 里摘出来换成占位符：marked 会把 \( \[ \{ _ | 当 Markdown 语法处理，导致公式乱码
function stashMath(md) {
  const maths = [];
  let out = md.replace(/(```[\s\S]*?```|`[^`\n]+`)|(\$\$[\s\S]+?\$\$|\\\[[\s\S]+?\\\]|\\\([\s\S]+?\\\)|\$(?!\s)[^$\n]+?(?<!\s)\$)/g,
    (m, code, math) => {
      if (code) return code;
      maths.push(math);
      return 'ZQMATHPLACEHOLDER' + (maths.length - 1) + 'ZQ';
    });
  return { md: out, maths };
}

function restoreMath(el, maths) {
  if (!maths.length) return;
  const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach(n => {
    if (n.nodeValue.indexOf('ZQMATHPLACEHOLDER') === -1) return;
    n.nodeValue = n.nodeValue.replace(/ZQMATHPLACEHOLDER(\d+)ZQ/g, (m, i) => maths[+i] || m);
  });
}

// 等 MathJax 启动完成再排版：慢设备/直接打开文档链接时 startup 可能尚未就绪，
// 若只判断 window.MathJax.typesetPromise 会跳过排版，页面上就一直显示原始 TeX（乱码）
function typesetArticle(el) {
  const mj = window.MathJax;
  if (!mj) return;
  const run = () => {
    if (mj.typesetPromise) return mj.typesetPromise([el]).catch(e => console.warn(e));
  };
  if (mj.startup && mj.startup.promise) {
    mj.startup.promise.then(run).catch(e => console.warn(e));
  } else {
    run();
  }
}

function openDoc(path) {
  const doc = byPath[path];
  if (!doc) { showWelcome(); return; }
  crumbEl.textContent = path;
  const withLinks = doc.content.replace(/\[\[([^\]]+)\]\]/g, (all, inner) => {
    const parts = inner.split('|');
    const targetRaw = parts[0].split('#')[0].trim();
    const label = (parts[1] || parts[0]).trim();
    const target = resolveLink(targetRaw);
    return target ? '[' + label + '](' + docLink(target) + ')' : label;
  });
  const stashed = stashMath(withLinks);
  let html = marked.parse(stashed.md);
  const refs = backlinks[path] || [];
  if (refs.length) {
    html += '<div class="backlinks"><h2>反向链接</h2><ul>' +
      refs.map(p => '<li><a href="' + docLink(p) + '">' +
        p.split('/').pop().replace(/\.(md|markdown|txt)$/i, '') + '</a></li>').join('') +
      '</ul></div>';
  }
  articleEl.innerHTML = html;
  articleEl.querySelectorAll('table').forEach(t => {
    const wrap = document.createElement('div');
    wrap.className = 'table-wrap';
    t.parentNode.insertBefore(wrap, t);
    wrap.appendChild(t);
  });
  restoreMath(articleEl, stashed.maths);
  typesetArticle(articleEl);
  document.title = doc.name.replace(/\.(md|markdown|txt)$/i, '') + ' · 知识库';
  document.querySelectorAll('.doc-item').forEach(el => {
    el.classList.toggle('active', el.dataset.path === path);
  });
  window.scrollTo({ top: 0 });
  sidebar.classList.remove('open'); overlay.classList.remove('show');
}

function route() {
  const raw = decodeURIComponent((location.hash || '').replace(/^#\//, ''));
  if (raw && byPath[raw]) openDoc(raw); else showWelcome();
}

searchEl.addEventListener('input', () => {
  renderTree(TREE, treeEl, searchEl.value.trim().toLowerCase());
  const raw = decodeURIComponent((location.hash || '').replace(/^#\//, ''));
  document.querySelectorAll('.doc-item').forEach(el => el.classList.toggle('active', el.dataset.path === raw));
});

renderTree(TREE, treeEl, '');
window.addEventListener('hashchange', route);
route();
window.addEventListener('load', () => {
  const raw = decodeURIComponent((location.hash || '').replace(/^#\//, ''));
  if (raw && byPath[raw]) typesetArticle(articleEl);
});
</script>
</body>
</html>
"""

html_out = TEMPLATE.replace("__MARKED__", MARKED).replace("__MATHJAX__", MATHJAX).replace("__DATA__", data_json)
OUT.write_text(html_out, encoding="utf-8")
print(f"已生成 {OUT}（{len(html_out) / 1024:.0f} KB）")