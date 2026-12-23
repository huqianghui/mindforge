import type { WikiGraph, WikiNode } from '../types';

// 洞察页的数据：把图谱展平成一行一条 Claim，筛选与聚合都在这张表上做
export interface ClaimRow {
  id: string; // nodeId#序号
  nodeId: string;
  nodeTitle: string;
  type: WikiNode['type'];
  category: string;
  tags: string[];
  /** 关联这个节点的 gap 主题 slug（来自差距报告 trends 的 nodes） */
  gaps: string[];
  claimId: string;
  statement: string;
  /** 待验证 / 可用 / 已验证 */
  grade: string;
  status: string;
  timeClass: string;
  lastVerified: string;
  evidenceCount: number;
  source: string;
  firstSeen: string;
  lastUpdated: string;
  evidence?: string;
}

export const UNCATEGORIZED = '未分类';

export function flatten(graph: WikiGraph, nodeGaps: Map<string, string[]> = new Map()): ClaimRow[] {
  return graph.nodes.flatMap((n) =>
    n.claims.map((c, i) => ({
      id: `${n.id}#${i}`,
      nodeId: n.id,
      nodeTitle: n.title,
      type: n.type,
      category: n.category || UNCATEGORIZED,
      tags: n.tags,
      gaps: nodeGaps.get(n.id) ?? [],
      claimId: c.id,
      statement: c.statement,
      grade: c.grade || '待验证',
      status: c.status,
      timeClass: c.time_class,
      lastVerified: c.last_verified,
      evidenceCount: c.evidence_items?.length ?? 0,
      source: c.source,
      firstSeen: c.first_seen,
      lastUpdated: c.last_updated,
      evidence: c.evidence,
    })),
  );
}

export interface Filters {
  types: string[];
  statuses: string[];
  categories: string[];
  tag: string | null;
  gap: string | null; // gap 主题 slug
  month: string | null; // last_updated 的 YYYY-MM
  grades: string[];
  q: string;
}

export const EMPTY: Filters = { types: [], statuses: [], categories: [], tag: null, gap: null, month: null, grades: [], q: '' };

export function apply(rows: ClaimRow[], f: Filters, except?: keyof Filters): ClaimRow[] {
  const q = f.q.trim().toLowerCase();
  return rows.filter(
    (r) =>
      (except === 'types' || f.types.length === 0 || f.types.includes(r.type)) &&
      (except === 'statuses' || f.statuses.length === 0 || f.statuses.includes(r.status)) &&
      (except === 'categories' || f.categories.length === 0 || f.categories.includes(r.category)) &&
      (except === 'tag' || !f.tag || r.tags.includes(f.tag)) &&
      (except === 'gap' || !f.gap || r.gaps.includes(f.gap)) &&
      (except === 'month' || !f.month || r.lastUpdated.startsWith(f.month)) &&
      (except === 'grades' || f.grades.length === 0 || f.grades.includes(r.grade)) &&
      (!q || r.statement.toLowerCase().includes(q) || r.nodeTitle.toLowerCase().includes(q)),
  );
}

// 筛选条件写进 hash 的查询串：#/insights?type=concept&status=stale&cat=...，刷新与分享都能还原
export function parseFilters(query: string): Filters {
  const p = new URLSearchParams(query);
  const list = (k: string) => (p.get(k) ? p.get(k)!.split(',').filter(Boolean) : []);
  return {
    types: list('type'),
    statuses: list('status'),
    categories: list('cat'),
    tag: p.get('tag'),
    gap: p.get('gap'),
    month: p.get('month'),
    grades: list('grade'),
    q: p.get('q') ?? '',
  };
}

export function stringifyFilters(f: Filters): string {
  const p = new URLSearchParams();
  if (f.types.length) p.set('type', f.types.join(','));
  if (f.statuses.length) p.set('status', f.statuses.join(','));
  if (f.categories.length) p.set('cat', f.categories.join(','));
  if (f.tag) p.set('tag', f.tag);
  if (f.gap) p.set('gap', f.gap);
  if (f.month) p.set('month', f.month);
  if (f.grades.length) p.set('grade', f.grades.join(','));
  if (f.q) p.set('q', f.q);
  return p.toString();
}

/** 列表里切换一个值：有就去掉，没有就加上 */
export const toggle = (xs: string[], x: string) => (xs.includes(x) ? xs.filter((v) => v !== x) : [...xs, x]);

// Claim 的 source 是去掉空格的文章标题；两边去掉空白和标点后比较，用来从 Claim 跳回原文
export const norm = (s: string) => s.replace(/[\s\p{P}\p{S}]+/gu, '').toLowerCase();
