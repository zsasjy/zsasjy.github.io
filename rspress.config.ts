import path from 'node:path';
import { defineConfig } from '@rspress/core';
import { pluginAlgolia } from '@rspress/plugin-algolia';

const appId = process.env.ALGOLIA_APP_ID ?? '';
const apiKey = process.env.ALGOLIA_SEARCH_API_KEY ?? '';
const indexName = process.env.ALGOLIA_INDEX_NAME ?? 'comfyui_nodes';

const hasAlgolia = Boolean(appId && apiKey);

export default defineConfig({
  title: 'ComfyUI 节点完全手册',
  description:
    'ComfyUI v0.42.1 全部 679 个内置节点的中文说明：用途、参数、接线方式与端口示意图。',
  lang: 'zh-CN',
  logo: '/logo.svg',
  icon: '/logo.svg',
  plugins: hasAlgolia ? [pluginAlgolia()] : [],
  route: {
    // 静态托管（GitHub Pages / 任意 http server）不做 URL 重写，
    // 关掉 cleanUrls 让链接带 .html，避免 /foo 这类地址 404。
    cleanUrls: false,
    cleanUrlsRedirect: false,
  },
  search: {
    searchHooks: path.resolve(process.cwd(), 'search.tsx'),
  },
  source: {
    define: {
      __ALGOLIA_APP_ID__: JSON.stringify(hasAlgolia ? appId : ''),
      __ALGOLIA_API_KEY__: JSON.stringify(hasAlgolia ? apiKey : ''),
      __ALGOLIA_INDEX__: JSON.stringify(indexName),
    },
  },
  themeConfig: {
    darkMode: true,
    outline: { level: [2] },
    lastUpdated: false,
    editLink: false,
    enableContentAnimation: true,
    footer: {
      message:
        '节点与参数取自本机 ComfyUI v0.42.1 的节点注册表；仅覆盖官方内置节点，不含第三方插件。',
    },
    socialLinks: [],
  },
  markdown: {
    checkDeadLinks: false,
    image: {
      checkDeadImages: false,
    },
  },
});
