import type { OnSearch } from '@rspress/core/theme';

/**
 * 搜索后处理（针对本手册 679 个同构节点页做的三点优化）：
 *
 * 1. 合并同一页面：默认全文索引按段落出结果，长参数表的节点页会刷出五六条几乎相同的结果。
 *    这里按 link（忽略 #锚点）分桶，每页最多保留 2 条，且「标题命中」排在「正文命中」之前。
 * 2. 标题优先：本手册每页标题形如「加载图像（LoadImage）」，搜 Image 时真正的节点页
 *    应该排在正文里恰好出现该词的页面之前。用「关键词在标题中的位置 + 标题长度」打分重排分桶。
 * 3. 总量收敛到 24 条。
 */
const onSearch: OnSearch = async (query, defaultSearchResult) => {
  const q = String(query || '')
    .trim()
    .toLowerCase();
  const groups = defaultSearchResult as any[];
  if (!Array.isArray(groups)) return [];

  for (const group of groups) {
    const list = group?.result;
    if (!Array.isArray(list)) continue;

    const order: string[] = [];
    const buckets = new Map<string, any[]>();
    for (const item of list) {
      const raw = String(item?.link ?? item?.path ?? '');
      const key = raw.split('#')[0] || String(item?.title ?? '');
      if (!buckets.has(key)) {
        buckets.set(key, []);
        order.push(key);
      }
      buckets.get(key)!.push(item);
    }

    const scoreOf = (key: string) => {
      const arr = buckets.get(key)!;
      const titleItem = arr.find((it) => it?.type === 'title') ?? arr[0];
      const t = String(titleItem?.title ?? '').toLowerCase();
      if (!q) return 0;
      const idx = t.indexOf(q);
      if (idx < 0) return 0;
      return 100 - idx * 4 - Math.min(40, t.length / 2);
    };

    const keys = order.slice().sort((a, b) => scoreOf(b) - scoreOf(a));

    const kept: any[] = [];
    for (const key of keys) {
      const arr = buckets.get(key)!.slice(0, 2);
      arr.sort((a, b) => (b?.type === 'title' ? 1 : 0) - (a?.type === 'title' ? 1 : 0));
      kept.push(...arr);
      if (kept.length >= 24) break;
    }
    group.result = kept.slice(0, 24);
  }

  return [];
};

export { onSearch };
