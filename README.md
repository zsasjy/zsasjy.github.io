# ComfyUI 节点完全手册 · Rspress 站点

把原来那份单文件 HTML 手册重构成 Rspress 文档站：679 个内置节点一个页面，12 章分区，Algolia 搜索，Minimal 主题。

顺便修掉了旧版最影响使用的问题：**搜索后正文出现空白区块**。旧版是手写的过滤脚本，命中后把节点卡片隐藏了但留下了分类标题和占位容器，于是滚到下面就只剩一片空白。现在搜索走 Rspress 的搜索面板，结果是独立浮层，页面本身不再被过滤打乱。

## 快速开始

```bash
npm install
npm run dev        # http://localhost:3000
npm run build      # 产物在 doc_build/
npm run preview    # 本地预览构建产物
```

## 这次做了什么

**1. 站点化**：679 个节点各自一页（`/nodes/02/KSampler`），12 个章节页（`/chapters/01-model-loading`），外加一个按章节分组的全量索引页。侧栏只放「指南 / 章节目录 / 全部节点索引」，节点页隐藏侧栏，正文更宽。

**2. Minimal 主题**：Rspress 官方在 [ui/themes](https://rspress.rs/ui/themes) 提供了 Minimal 预设（黑白灰、细边框、柔和圆角，灵感来自 Ruixen UI），但预设源码尚未随 v2 包发布。这里按它公开的色板复刻：

| 用途 | 浅色 | 深色 |
| --- | --- | --- |
| 主色 accent | `#18181b` | `#fafafa` |
| 背景 | `#ffffff` | `#09090b` |
| 柔和底 | `#fafafa` | `#18181b` |
| 边框 | `#e4e4e7` | `#27272a` |
| 正文 | `#18181b` | `#f4f4f5` |

同时按 Minimal 的「不分隔」原则去掉了 h2 的横线，卡片统一成 1px 细边框 + 14px 圆角，首页 hero 去掉了默认渐变。全部写在 `theme/minimal.css`，只覆盖 CSS 变量和少量类，没有 eject 组件。

**3. Algolia 搜索**：接入 `@rspress/plugin-algolia`，并用 `theme/index.tsx` 覆盖 `Search` 组件。配置三个环境变量即生效：

```bash
ALGOLIA_APP_ID=你的AppID \
ALGOLIA_SEARCH_API_KEY=你的SearchKey \
ALGOLIA_INDEX_NAME=comfyui_nodes \
npm run build
```

没有配置时自动回退到 Rspress 内置的本地全文搜索（`flexsearch`），所以 `npm run dev` 开箱就能搜，不用先申请账号。

索引建议（DocSearch 爬虫或自建索引都适用）：以页面 URL 作为 `distinct` 键、`distinct: true`，字段保留 `title`（页面标题）、`hierarchy`（章节层级）、`content`（正文片段）、`url`。这样每个节点页只会出一条主结果，而不是像默认全文索引那样一个长参数表刷出五六条。

**4. 搜索后处理**：`search.tsx` 里挂了 `searchHooks.onSearch`，对内置搜索的结果做两件事——同一页面最多留 2 条（标题命中优先），总量收敛到 24 条。原因是本手册 679 个页面结构高度同构，参数表里的 `IMAGE`、`LATENT` 这类词会大量重复命中。

## 目录结构

```
comfyui-rspress/
├── rspress.config.ts       # 站点配置（插件、Algolia 开关、主题）
├── search.tsx              # 搜索后处理钩子
├── theme/
│   ├── index.tsx           # 主题入口，按环境变量切换 Algolia / 内置搜索
│   └── minimal.css         # Minimal 主题变量与细节覆盖
├── docs/
│   ├── index.mdx           # 首页
│   ├── _nav.json           # 顶部导航
│   ├── _meta.json          # 侧栏结构
│   ├── tutorials/          # 教程：安装、界面、首个工作流、模型、提示词、快捷键
│   ├── guide/              # 阅读指南、报错排查
│   ├── chapters/           # 12 个章节页
│   └── nodes/              # 679 个节点页（按 01–12 分目录）
├── docs/public/svg/        # 689 张示意图（679 端口图 + 10 工作流全景图）
├── data/nodes_enriched.json# 节点数据快照（生成页面用）
├── scripts/gen_site.py     # 从数据快照重新生成 docs/
└── doc_build/              # 构建产物
```

## 内容从哪来

页面不是手写的，是从 ComfyUI 自身导出的：

1. `export_nodes.py`（在原工程里）用 ComfyUI 的 `.venv` 跑 `nodes.init_builtin_extra_nodes()`，遍历 `NODE_CLASS_MAPPINGS` 导出节点的 `INPUT_TYPES`、`RETURN_TYPES`、分类。
2. `parse.py` 合并官方多语言节点文档（`comfyui_embedded_docs` 的 `zh.md`），补齐中文名、用途说明、参数解释，并按端口类型推导上下游接法。
3. `scripts/gen_site.py` 读 `data/nodes_enriched.json`，生成 MDX 页面、章节页、导航与 `_meta.json`。

只要替换 `data/nodes_enriched.json` 再跑一次 `python3 scripts/gen_site.py`，就能刷出新版本 ComfyUI 的节点。

## 部署

`rspress.config.ts` 里显式关掉了 clean URLs（`route.cleanUrls: false`），链接形如 `/tutorials/shortcuts.html`，任何纯静态托管都能直接跑，不需要服务器做 URL 重写：

- **GitHub Pages**：产物推 `gh-pages` 分支或走 Actions，注意配 `base: '/仓库名/'`。
- **Nginx**：指向 `doc_build` 即可，无需 `try_files` 回退。
- **Vercel / Netlify / Cloudflare Pages**：目录选 `doc_build`。

想换回无后缀 URL，把 `cleanUrls` 改回 `true`，同时确认托管方支持 `$uri.html` 回退，否则全站 404。

## 已知边界

- **只含官方内置节点**（`nodes.py` 与 `comfy_extras/`），不含 Impact Pack、WAS、Comfyroll 等第三方插件——插件节点随版本漂移太快，混进来参数表很快过期。
- 数据版本：ComfyUI **v0.42.1**。
- Minimal 是「按官方色板复刻」，不是官方 preset 原包；官方包发布后可直接替换 `theme/` 下的样式。
- 搜索质量：宽泛英文词（如 `Image`）会命中大量含该词的节点名，建议用节点内部名（`LoadImage`）或中文名（`加载图像`）检索。
