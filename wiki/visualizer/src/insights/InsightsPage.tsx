import { useEffect, useMemo, useState } from 'react';
import Box from '@mui/material/Box';
import Paper from '@mui/material/Paper';
import Typography from '@mui/material/Typography';
import Chip from '@mui/material/Chip';
import Link from '@mui/material/Link';
import TextField from '@mui/material/TextField';
import Button from '@mui/material/Button';
import CircularProgress from '@mui/material/CircularProgress';
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Legend,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import { docHash, useContentIndex } from '../docs/content';
import { GRADE_COLORS, GRADES, NODE_COLORS, NODE_TYPE_LABELS, RELATION_TYPE_LABELS, SUPPORT_LEVELS } from '../theme';
import { useHistory, useWikiGraph } from '../timeline/history';
import { buildTopics, LINE_COLORS, reportsWithTrends, sortTopics, STATE_LABELS } from '../gaps/topics';
import { apply, EMPTY, flatten, norm, parseFilters, stringifyFilters, toggle } from './claims';
import type { ClaimRow, Filters } from './claims';

const ACTIVE = '#66bb6a';
const STALE = '#ef9a9a';
const STATUS_COLORS: Record<string, string> = { active: ACTIVE, stale: STALE, conflicting: '#ce93d8', outdated: '#bdbdbd' };
const SUPPORT_COLORS: Record<string, string> = { 有依据: '#43a047', 依据弱: '#ffb74d', 无依据: '#e0e0e0' };

function readQuery(): string {
  const h = window.location.hash;
  const i = h.indexOf('?');
  return i < 0 ? '' : h.slice(i + 1);
}

function Panel({ title, note, children }: { title: string; note?: string; children: React.ReactNode }) {
  return (
    <Paper variant="outlined" sx={{ p: 2, minWidth: 0 }}>
      <Typography variant="subtitle2" sx={{ fontWeight: 700 }}>{title}</Typography>
      {note && <Typography variant="caption" sx={{ color: 'text.secondary', display: 'block', mb: 1 }}>{note}</Typography>}
      {children}
    </Paper>
  );
}

function FilterGroup({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <Box sx={{ mb: 2 }}>
      <Typography variant="caption" sx={{ fontWeight: 700, color: 'text.secondary', display: 'block', mb: 0.75 }}>{label}</Typography>
      <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 0.5 }}>{children}</Box>
    </Box>
  );
}

export default function InsightsPage() {
  const graph = useWikiGraph();
  const index = useContentIndex();
  const { history } = useHistory();
  const [f, setF] = useState<Filters>(() => parseFilters(readQuery()));
  const [nodeId, setNodeId] = useState<string | null>(null);

  // 筛选写回 hash（replaceState 不产生历史记录，也不触发 App 的路由刷新）
  useEffect(() => {
    const q = stringifyFilters(f);
    window.history.replaceState(null, '', `#/insights${q ? `?${q}` : ''}`);
  }, [f]);

  // gap 主题 → 关联节点：来自每期报告 trends 的 nodes，按"持续 → 热度"排序
  const gapTopics = useMemo(() => {
    if (!history?.gapTopics) return [];
    return sortTopics(buildTopics(reportsWithTrends(history), history.gapTopics));
  }, [history]);
  const nodeGaps = useMemo(() => {
    const m = new Map<string, string[]>();
    for (const t of gapTopics) for (const n of t.nodes) m.set(n.node, [...(m.get(n.node) ?? []), t.slug]);
    return m;
  }, [gapTopics]);
  const rows = useMemo(() => (graph ? flatten(graph, nodeGaps) : []), [graph, nodeGaps]);
  const filtered = useMemo(() => apply(rows, f), [rows, f]);
  const set = (patch: Partial<Filters>) => { setF((prev) => ({ ...prev, ...patch })); setNodeId(null); };

  // 每个图都用"除自己那一维以外"的筛选结果，点自己时还能看到别的选项
  const byCategory = useMemo(() => {
    const m = new Map<string, { name: string; active: number; stale: number }>();
    for (const r of apply(rows, f, 'categories')) {
      const x = m.get(r.category) ?? { name: r.category, active: 0, stale: 0 };
      if (r.status === 'stale') x.stale++;
      else x.active++;
      m.set(r.category, x);
    }
    return [...m.values()].sort((a, b) => b.active + b.stale - (a.active + a.stale));
  }, [rows, f]);
  const byGrade = useMemo(() => {
    const src = apply(rows, f, 'grades');
    return GRADES.map((g) => ({ grade: g, count: src.filter((r) => r.grade === g).length }));
  }, [rows, f]);
  const byMonth = useMemo(() => {
    const m = new Map<string, { month: string; active: number; stale: number }>();
    for (const r of apply(rows, f, 'month')) {
      const k = r.lastUpdated.slice(0, 7);
      const x = m.get(k) ?? { month: k, active: 0, stale: 0 };
      if (r.status === 'stale') x.stale++;
      else x.active++;
      m.set(k, x);
    }
    return [...m.values()].sort((a, b) => a.month.localeCompare(b.month));
  }, [rows, f]);
  const byRelation = useMemo(() => {
    if (!graph) return [];
    const nodes = new Set(filtered.map((r) => r.nodeId));
    // 每种关系按依据强弱分段：有依据 = 有可用以上的 Claim 指向这条边
    const c = new Map<string, Record<string, number>>();
    for (const l of graph.links) {
      if (!nodes.has(l.source) || !nodes.has(l.target)) continue;
      const x = c.get(l.relation_type) ?? {};
      const s = l.support ?? '无依据';
      x[s] = (x[s] ?? 0) + 1;
      c.set(l.relation_type, x);
    }
    const total = (x: Record<string, number>) => Object.values(x).reduce((a, b) => a + b, 0);
    return [...c.entries()].map(([k, x]) => ({ name: RELATION_TYPE_LABELS[k] ?? k, key: k, ...x, total: total(x) })).sort((a, b) => b.total - a.total);
  }, [graph, filtered]);
  const gapCounts = useMemo(() => {
    const c = new Map<string, number>();
    for (const r of apply(rows, f, 'gap')) for (const g of r.gaps) c.set(g, (c.get(g) ?? 0) + 1);
    return c;
  }, [rows, f]);
  const tags = useMemo(() => {
    const c = new Map<string, number>();
    for (const r of apply(rows, f, 'tag')) for (const t of r.tags) if (t !== 'wiki' && t !== r.type) c.set(t, (c.get(t) ?? 0) + 1);
    return [...c.entries()].sort((a, b) => b[1] - a[1]).slice(0, 24);
  }, [rows, f]);

  // 钻取：节点列表 → 节点的 Claims → 原文
  const nodes = useMemo(() => {
    const m = new Map<string, { id: string; title: string; type: string; category: string; claims: ClaimRow[] }>();
    for (const r of filtered) {
      const x = m.get(r.nodeId) ?? { id: r.nodeId, title: r.nodeTitle, type: r.type, category: r.category, claims: [] };
      x.claims.push(r);
      m.set(r.nodeId, x);
    }
    return [...m.values()].sort((a, b) => b.claims.length - a.claims.length);
  }, [filtered]);
  const docByTitle = useMemo(() => new Map(index?.docs.map((d) => [norm(d.title), d.path]) ?? []), [index]);
  const current = nodes.find((n) => n.id === nodeId) ?? null;
  const gap = gapTopics.find((t) => t.slug === f.gap) ?? null;
  const linked = gapTopics.filter((t) => t.nodes.length > 0);

  if (!graph || !index) {
    return <Box sx={{ flex: 1, display: 'flex', alignItems: 'center', justifyContent: 'center' }}><CircularProgress /></Box>;
  }

  const usable = filtered.filter((r) => r.grade === '可用' || r.grade === '已验证').length;
  const pct = (n: number) => (filtered.length ? `${Math.round((n / filtered.length) * 100)}%` : '-');
  const stale = filtered.filter((r) => r.status === 'stale').length;
  const active: string[] = [
    ...f.types.map((t) => `类型：${NODE_TYPE_LABELS[t]}`),
    ...f.statuses.map((s) => `状态：${s}`),
    ...f.categories.map((c) => `分类：${c}`),
    ...(f.tag ? [`标签：${f.tag}`] : []),
    ...(f.gap ? [`Gap 主题：${gapTopics.find((t) => t.slug === f.gap)?.label ?? f.gap}`] : []),
    ...(f.month ? [`更新月份：${f.month}`] : []),
    ...f.grades.map((g) => `等级：${g}`),
    ...(f.q ? [`关键词：${f.q}`] : []),
  ];

  return (
    <Box sx={{ flex: 1, display: 'flex', overflow: 'hidden', bgcolor: 'background.default' }}>
      {/* 左侧筛选 */}
      <Box sx={{ width: 260, flexShrink: 0, borderRight: 1, borderColor: 'divider', p: 2, overflow: 'auto', bgcolor: '#fff', display: { xs: 'none', md: 'block' } }}>
        <TextField size="small" fullWidth placeholder="搜索 Claim 或节点" value={f.q} onChange={(e) => set({ q: e.target.value })} sx={{ mb: 2 }} />
        <FilterGroup label="类型">
          {Object.entries(NODE_TYPE_LABELS).map(([k, label]) => (
            <Chip key={k} size="small" label={label} onClick={() => set({ types: toggle(f.types, k) })}
              sx={{ bgcolor: f.types.includes(k) ? NODE_COLORS[k] : undefined, color: f.types.includes(k) ? '#fff' : undefined }} variant={f.types.includes(k) ? 'filled' : 'outlined'} />
          ))}
        </FilterGroup>
        <FilterGroup label="状态">
          {Object.keys(STATUS_COLORS).map((s) => (
            <Chip key={s} size="small" label={s} onClick={() => set({ statuses: toggle(f.statuses, s) })}
              sx={{ bgcolor: f.statuses.includes(s) ? STATUS_COLORS[s] : undefined }} variant={f.statuses.includes(s) ? 'filled' : 'outlined'} />
          ))}
        </FilterGroup>
        <FilterGroup label="等级（按证据计算）">
          {GRADES.map((g) => (
            <Chip key={g} size="small" label={g} onClick={() => set({ grades: toggle(f.grades, g) })}
              sx={{ bgcolor: f.grades.includes(g) ? GRADE_COLORS[g] : undefined, color: f.grades.includes(g) ? '#fff' : undefined }} variant={f.grades.includes(g) ? 'filled' : 'outlined'} />
          ))}
        </FilterGroup>
        <FilterGroup label="分类">
          {byCategory.map((c) => (
            <Chip key={c.name} size="small" label={`${c.name} ${c.active + c.stale}`} onClick={() => set({ categories: toggle(f.categories, c.name) })}
              color={f.categories.includes(c.name) ? 'primary' : 'default'} variant={f.categories.includes(c.name) ? 'filled' : 'outlined'} />
          ))}
        </FilterGroup>
        {linked.length > 0 && (
          <FilterGroup label={`Gap 主题（${linked.length}/${gapTopics.length} 有关联节点）`}>
            {linked.map((t) => {
              const on = f.gap === t.slug;
              const color = LINE_COLORS[t.line] ?? LINE_COLORS.other;
              return (
                <Chip key={t.slug} size="small" label={`${t.label} ${gapCounts.get(t.slug) ?? 0}`}
                  title={`${STATE_LABELS[t.state].label} · 出现 ${t.appearances.length} 期 · 关联 ${t.nodes.length} 个节点`}
                  onClick={() => set({ gap: on ? null : t.slug })}
                  variant={on ? 'filled' : 'outlined'}
                  sx={{ borderColor: color, color: on ? '#fff' : color, bgcolor: on ? color : undefined }} />
              );
            })}
          </FilterGroup>
        )}
        <FilterGroup label="标签（前 24）">
          {tags.map(([t, n]) => (
            <Chip key={t} size="small" label={`${t} ${n}`} onClick={() => set({ tag: f.tag === t ? null : t })}
              color={f.tag === t ? 'secondary' : 'default'} variant={f.tag === t ? 'filled' : 'outlined'} />
          ))}
        </FilterGroup>
      </Box>

      <Box sx={{ flex: 1, overflow: 'auto', p: { xs: 2, md: 3 } }}>
        <Box sx={{ display: 'flex', alignItems: 'baseline', gap: 2, flexWrap: 'wrap', mb: 1 }}>
          <Typography variant="h5" sx={{ fontWeight: 700 }}>洞察</Typography>
          <Typography variant="body2" sx={{ color: 'text.secondary' }}>图谱数据生成于 {graph.generated_at.slice(0, 10)} · 点图表上的柱子即可筛选</Typography>
        </Box>
        {active.length > 0 && (
          <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 0.5, alignItems: 'center', mb: 2 }}>
            {active.map((a) => <Chip key={a} size="small" label={a} variant="outlined" />)}
            <Button size="small" onClick={() => set(EMPTY)}>清除全部</Button>
          </Box>
        )}

        {gap && (
          <Paper variant="outlined" sx={{ p: 1.5, mb: 2, borderLeft: 4, borderLeftColor: LINE_COLORS[gap.line] ?? LINE_COLORS.other }}>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, flexWrap: 'wrap' }}>
              <Typography variant="subtitle2" sx={{ fontWeight: 700 }}>Gap 主题：{gap.label}</Typography>
              <Chip size="small" label={STATE_LABELS[gap.state].label} sx={{ height: 18, fontSize: 11, color: '#fff', bgcolor: STATE_LABELS[gap.state].color }} />
              <Typography variant="caption" sx={{ color: 'text.secondary' }}>
                出现 {gap.appearances.length} 期（{gap.firstSeen} → {gap.lastSeen}）· 连续 {gap.streak} 期 · 关联 {gap.nodes.length} 个节点
              </Typography>
              <Link href={`#/gaps?topic=${gap.slug}`} variant="caption" sx={{ ml: 'auto' }}>在差距追踪页看每期说法 →</Link>
            </Box>
            <Typography variant="body2" sx={{ color: 'text.secondary', mt: 0.5 }}>最近一期：{gap.appearances.at(-1)!.trends.map((t) => t.title).join(' / ')}</Typography>
          </Paper>
        )}

        <Box sx={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(150px, 1fr))', gap: 1.5, mb: 2.5 }}>
          {[
            ['Claims', filtered.length],
            ['节点', nodes.length],
            ['可用及以上', pct(usable)],
            ['待验证', filtered.length - usable],
            ['stale 占比', pct(stale)],
          ].map(([label, value]) => (
            <Paper key={label} variant="outlined" sx={{ p: 1.5 }}>
              <Typography variant="caption" sx={{ color: 'text.secondary' }}>{label}</Typography>
              <Typography variant="h5" sx={{ fontWeight: 700 }}>{value}</Typography>
            </Paper>
          ))}
        </Box>

        <Box sx={{ display: 'grid', gridTemplateColumns: { xs: '1fr', lg: '1fr 1fr' }, gap: 2, mb: 2.5 }}>
          <Panel title="分类 × 状态" note="点某个分类，只看这个分类">
            <ResponsiveContainer width="100%" height={Math.max(220, byCategory.length * 26)}>
              <BarChart data={byCategory} layout="vertical" margin={{ left: 8, right: 16 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#eee" />
                <XAxis type="number" fontSize={11} />
                <YAxis type="category" dataKey="name" width={130} fontSize={11} interval={0} />
                <Tooltip />
                <Legend />
                <Bar dataKey="active" stackId="s" fill={ACTIVE} cursor="pointer" onClick={(d) => set({ categories: toggle(f.categories, (d as unknown as { name: string }).name) })} />
                <Bar dataKey="stale" stackId="s" fill={STALE} cursor="pointer" onClick={(d) => set({ categories: toggle(f.categories, (d as unknown as { name: string }).name) })} />
              </BarChart>
            </ResponsiveContainer>
          </Panel>
          <Box sx={{ display: 'grid', gap: 2 }}>
            <Panel title="等级分布" note="等级由证据项算出：亲历支持为已验证，一手来源或两家独立来源为可用；点某一档只看这一档">
              <ResponsiveContainer width="100%" height={170}>
                <BarChart data={byGrade}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#eee" />
                  <XAxis dataKey="grade" fontSize={11} />
                  <YAxis fontSize={11} />
                  <Tooltip />
                  <Bar dataKey="count" name="Claims" cursor="pointer" onClick={(d) => set({ grades: toggle(f.grades, (d as unknown as { grade: string }).grade) })}>
                    {byGrade.map((b) => <Cell key={b.grade} fill={GRADE_COLORS[b.grade]} />)}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </Panel>
            <Panel title="按月更新" note="Claim 最后更新的月份；点某个月只看这个月">
              <ResponsiveContainer width="100%" height={170}>
                <BarChart data={byMonth}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#eee" />
                  <XAxis dataKey="month" fontSize={11} />
                  <YAxis fontSize={11} />
                  <Tooltip />
                  <Bar dataKey="active" stackId="m" fill={ACTIVE} cursor="pointer" onClick={(d) => { const m = (d as unknown as { month: string }).month; set({ month: f.month === m ? null : m }); }} />
                  <Bar dataKey="stale" stackId="m" fill={STALE} cursor="pointer" onClick={(d) => { const m = (d as unknown as { month: string }).month; set({ month: f.month === m ? null : m }); }} />
                </BarChart>
              </ResponsiveContainer>
            </Panel>
          </Box>
        </Box>

        <Box sx={{ display: 'grid', gridTemplateColumns: { xs: '1fr', lg: '1fr 2fr' }, gap: 2 }}>
          <Panel title={`节点（${nodes.length}）`} note="按符合条件的 Claim 数排序；点一个节点看它的 Claims">
            <Box sx={{ maxHeight: 520, overflow: 'auto' }}>
              {nodes.map((n) => (
                <Box key={n.id} onClick={() => setNodeId(n.id)}
                  sx={{ display: 'flex', alignItems: 'center', gap: 1, py: 0.75, px: 1, borderRadius: 1, cursor: 'pointer', bgcolor: n.id === nodeId ? '#e8eaf6' : undefined, '&:hover': { bgcolor: '#f5f5f5' } }}>
                  <Box sx={{ width: 8, height: 8, borderRadius: '50%', bgcolor: NODE_COLORS[n.type], flexShrink: 0 }} />
                  <Typography variant="body2" sx={{ flex: 1, minWidth: 0, overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>{n.title}</Typography>
                  <Typography variant="caption" sx={{ color: 'text.secondary' }}>{n.claims.length}</Typography>
                </Box>
              ))}
            </Box>
          </Panel>
          <Panel title={current ? current.title : '选择左侧的节点'} note={current ? `${NODE_TYPE_LABELS[current.type]} · ${current.category}` : undefined}>
            {current ? (
              <>
                {index.byStem.get(current.id) && (
                  <Link href={docHash(index.byStem.get(current.id)!.path)} variant="body2" sx={{ fontWeight: 600 }}>打开节点原文 →</Link>
                )}
                <Box sx={{ mt: 1.5, maxHeight: 480, overflow: 'auto' }}>
                  {current.claims.map((c) => {
                    const src = docByTitle.get(norm(c.source));
                    return (
                      <Box key={c.id} sx={{ py: 1.25, borderBottom: 1, borderColor: 'divider' }}>
                        <Link href={docHash(`wiki/claims/${c.claimId}.md`)} variant="body2" underline="hover" color="inherit" title={`${c.claimId}：打开这条 Claim`} sx={{ lineHeight: 1.6, display: 'block' }}>{c.statement}</Link>
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mt: 0.75, flexWrap: 'wrap' }}>
                          <Chip size="small" label={c.grade} sx={{ height: 18, fontSize: 11, color: '#fff', bgcolor: GRADE_COLORS[c.grade] }} />
                          <Chip size="small" label={c.status} sx={{ height: 18, fontSize: 11, bgcolor: STATUS_COLORS[c.status] ?? ACTIVE }} />
                          <Typography variant="caption" sx={{ color: 'text.secondary' }}>
                            {c.timeClass || '未分类'} · 证据 {c.evidenceCount} 项{c.lastVerified ? ` · 核实 ${c.lastVerified}` : ''} · 更新 {c.lastUpdated}
                          </Typography>
                          {src ? (
                            <Link href={docHash(src)} variant="caption">来源：{c.source} →</Link>
                          ) : (
                            <Typography variant="caption" sx={{ color: 'text.secondary' }}>来源：{c.source}</Typography>
                          )}
                        </Box>
                      </Box>
                    );
                  })}
                </Box>
              </>
            ) : (
              <Typography variant="body2" sx={{ color: 'text.secondary' }}>分类 → 节点 → Claim → 原文：先用左侧筛选或点图表缩小范围，再从节点列表里挑一个。</Typography>
            )}
          </Panel>
        </Box>

        <Box sx={{ mt: 2 }}>
          <Panel title="关系类型 × 依据" note="两端都在当前筛选结果里的关系；有依据 = 有可用以上的 Claim 说明这条边，依据弱 = 只有待验证的 Claim，无依据 = 没有 Claim 指向它">
            <ResponsiveContainer width="100%" height={200}>
              <BarChart data={byRelation}>
                <CartesianGrid strokeDasharray="3 3" stroke="#eee" />
                <XAxis dataKey="name" fontSize={11} />
                <YAxis fontSize={11} />
                <Tooltip />
                <Legend />
                {SUPPORT_LEVELS.map((s) => <Bar key={s} dataKey={s} stackId="r" fill={SUPPORT_COLORS[s]} />)}
              </BarChart>
            </ResponsiveContainer>
          </Panel>
        </Box>
      </Box>
    </Box>
  );
}
