// 维护界面：只在本机开发服务器里出现（npm run dev），读写都经过 wiki/scripts/maintain-server.py。
// 网站（GitHub Pages）上没有这个入口；所有写入由服务端的 claims.py 写入接口校验并记修改记录。
import { useCallback, useEffect, useMemo, useState } from 'react';
import Box from '@mui/material/Box';
import Paper from '@mui/material/Paper';
import Typography from '@mui/material/Typography';
import Chip from '@mui/material/Chip';
import Tabs from '@mui/material/Tabs';
import Tab from '@mui/material/Tab';
import TextField from '@mui/material/TextField';
import Button from '@mui/material/Button';
import Alert from '@mui/material/Alert';
import MenuItem from '@mui/material/MenuItem';
import List from '@mui/material/List';
import ListItemButton from '@mui/material/ListItemButton';
import ListItemText from '@mui/material/ListItemText';
import Dialog from '@mui/material/Dialog';
import DialogTitle from '@mui/material/DialogTitle';
import DialogContent from '@mui/material/DialogContent';
import DialogActions from '@mui/material/DialogActions';
import CircularProgress from '@mui/material/CircularProgress';

type ClaimRow = { id: string; statement: string; about: string[]; grade: string; status: string; cls: string; lastVerified: string; evidence: number };
type Score = { grade: string; confidence: number; why: string; last_verified: string | null; status: string; errors: string[] };
type HistoryRow = { time: string; actor: string; change: string; grade_change: string; reason: string; hash: string };
type ClaimDetail = { id: string; text: string; score: Score; history: HistoryRow[] };
type EdgeRow = { source: string; type: string; target: string; support: string; candidate: boolean; approved: boolean; claims: string[]; needsReview: boolean };
type RiskRow = ClaimRow & { notes: string[] };

const GRADE_COLOR: Record<string, 'success' | 'primary' | 'warning' | 'default'> = { 已验证: 'success', 可用: 'primary', 待验证: 'warning' };
const SUPPORT_COLOR: Record<string, 'success' | 'warning' | 'error'> = { 有依据: 'success', 依据弱: 'warning', 无依据: 'error' };

async function api<T>(path: string, body?: unknown): Promise<T> {
  const r = await fetch(`/api${path}`, body === undefined ? undefined : {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body),
  });
  return r.json() as Promise<T>;
}

function GradeChip({ grade }: { grade: string }) {
  return <Chip size="small" label={grade || '未迁移'} color={GRADE_COLOR[grade] ?? 'default'} variant="outlined" />;
}

// ---------------------------------------------------------------- Claim

function ClaimEditor({ id, onSaved }: { id: string; onSaved: () => void }) {
  const [detail, setDetail] = useState<ClaimDetail | null>(null);
  const [text, setText] = useState('');
  const [reason, setReason] = useState('');
  const [preview, setPreview] = useState<Score | null>(null);
  const [msg, setMsg] = useState<{ ok: boolean; message: string } | null>(null);

  const load = useCallback(() => {
    api<ClaimDetail>(`/claim/${id}`).then(d => { setDetail(d); setText(d.text); setPreview(null); });
  }, [id]);
  useEffect(() => { load(); }, [load]);  // 换一条 Claim 时父组件用 key 重建本组件，表单状态自然清空

  if (!detail) return <CircularProgress size={20} />;
  const s = preview ?? detail.score;
  const changed = text !== detail.text;
  return (
    <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1.5, minWidth: 0 }}>
      <Box sx={{ display: 'flex', gap: 1, alignItems: 'center', flexWrap: 'wrap' }}>
        <Typography variant="subtitle1" sx={{ fontWeight: 700 }}>{id}</Typography>
        <GradeChip grade={s.grade} />
        <Chip size="small" label={s.status} variant="outlined" />
        <Typography variant="caption" color="text.secondary">{s.why}{preview ? '（预览，未保存）' : ''}</Typography>
      </Box>
      {s.errors.length > 0 && <Alert severity="error">{s.errors.join('；')}</Alert>}
      <TextField multiline minRows={14} maxRows={28} value={text} onChange={e => setText(e.target.value)}
        slotProps={{ input: { sx: { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: 13 } } }} />
      <Typography variant="caption" color="text.secondary">
        证据项只能追加，或在说明里写「失效：原因」；等级、置信度、状态、最近核实由脚本算，改了也会被覆盖。
      </Typography>
      <Box sx={{ display: 'flex', gap: 1, alignItems: 'center' }}>
        <TextField size="small" label="理由（必填）" value={reason} onChange={e => setReason(e.target.value)} sx={{ flex: 1 }} />
        <Button disabled={!changed} onClick={() => api<Score>(`/claim/${id}/preview`, { text }).then(setPreview)}>预览等级</Button>
        <Button variant="contained" disabled={!changed || !reason.trim()}
          onClick={() => api<{ ok: boolean; message: string }>(`/claim/${id}`, { text, reason }).then(r => {
            setMsg(r); if (r.ok) { load(); setReason(''); onSaved(); }
          })}>保存</Button>
      </Box>
      {msg && <Alert severity={msg.ok ? 'success' : 'error'}>{msg.message}</Alert>}
      <Typography variant="subtitle2" sx={{ fontWeight: 700, mt: 1 }}>修改记录</Typography>
      {detail.history.length === 0 && <Typography variant="body2" color="text.secondary">还没有记录</Typography>}
      {[...detail.history].reverse().map((h, i) => (
        <Box key={i} sx={{ fontSize: 13, borderLeft: 3, borderColor: 'divider', pl: 1 }}>
          <b>{h.time}</b>｜{h.actor}｜{h.change}｜{h.grade_change}｜<span style={{ color: '#666' }}>{h.reason}</span>
        </Box>
      ))}
    </Box>
  );
}

function ClaimsTab({ claims, selected, setSelected, reload }: {
  claims: ClaimRow[]; selected: string | null; setSelected: (id: string) => void; reload: () => void;
}) {
  const [q, setQ] = useState('');
  const [grade, setGrade] = useState('');
  const [status, setStatus] = useState('');
  const [cls, setCls] = useState('');
  const rows = useMemo(() => {
    const k = q.trim().toLowerCase();
    return claims.filter(c =>
      (!k || c.id.includes(k) || c.statement.toLowerCase().includes(k) || c.about.some(a => a.includes(k))) &&
      (!grade || c.grade === grade) && (!status || c.status === status) && (!cls || c.cls === cls));
  }, [claims, q, grade, status, cls]);
  const sel = (label: string, v: string, set: (s: string) => void, opts: string[]) => (
    <TextField select size="small" label={label} value={v} onChange={e => set(e.target.value)} sx={{ minWidth: 110 }}>
      <MenuItem value="">全部</MenuItem>
      {opts.map(o => <MenuItem key={o} value={o}>{o}</MenuItem>)}
    </TextField>
  );
  return (
    <Box sx={{ display: 'grid', gridTemplateColumns: 'minmax(320px, 2fr) 3fr', gap: 2, height: '100%', minHeight: 0 }}>
      <Paper variant="outlined" sx={{ display: 'flex', flexDirection: 'column', minHeight: 0 }}>
        <Box sx={{ p: 1.5, display: 'flex', gap: 1, flexWrap: 'wrap' }}>
          <TextField size="small" label="检索 ID、论断、节点" value={q} onChange={e => setQ(e.target.value)} sx={{ flex: '1 1 100%' }} />
          {sel('等级', grade, setGrade, ['待验证', '可用', '已验证'])}
          {sel('状态', status, setStatus, ['active', 'stale', 'conflicting', 'outdated'])}
          {sel('时效类别', cls, setCls, ['产品与服务', '实测经验', '理论与方法'])}
          <Typography variant="caption" color="text.secondary" sx={{ alignSelf: 'center' }}>{rows.length} 条</Typography>
        </Box>
        <List dense sx={{ overflow: 'auto', flex: 1 }}>
          {rows.slice(0, 300).map(c => (
            <ListItemButton key={c.id} selected={c.id === selected} onClick={() => setSelected(c.id)}>
              <ListItemText primary={c.statement} secondary={`${c.id} · ${c.grade} · ${c.status} · ${c.cls}`}
                slotProps={{ primary: { noWrap: true, sx: { fontSize: 14 } } }} />
            </ListItemButton>
          ))}
          {rows.length > 300 && <Typography variant="caption" sx={{ p: 2, display: 'block' }}>只显示前 300 条，请缩小检索范围</Typography>}
        </List>
      </Paper>
      <Paper variant="outlined" sx={{ p: 2, overflow: 'auto', minHeight: 0 }}>
        {selected ? <ClaimEditor key={selected} id={selected} onSaved={reload} /> : <Typography color="text.secondary">从左边选一条 Claim</Typography>}
      </Paper>
    </Box>
  );
}

// ---------------------------------------------------------------- 关系审批

function EdgesTab({ openClaim }: { openClaim: (id: string) => void }) {
  const [rows, setRows] = useState<EdgeRow[] | null>(null);
  const [scope, setScope] = useState('待审');
  const [q, setQ] = useState('');
  const [act, setAct] = useState<{ e: EdgeRow; action: 'approve' | 'reject' } | null>(null);
  const [reason, setReason] = useState('');
  const [msg, setMsg] = useState<{ ok: boolean; message: string } | null>(null);
  const load = () => api<EdgeRow[]>('/edges').then(setRows);
  useEffect(() => { load(); }, []);
  const shown = useMemo(() => (rows ?? []).filter(e =>
    (scope === '全部' || (scope === '待审' ? e.needsReview : scope === '候选' ? e.candidate : e.support === scope)) &&
    (!q || e.source.includes(q) || e.target.includes(q))), [rows, scope, q]);
  if (!rows) return <CircularProgress size={20} />;
  const counts = { 待审: rows.filter(e => e.needsReview).length, 候选: rows.filter(e => e.candidate).length };
  return (
    <Paper variant="outlined" sx={{ p: 2, height: '100%', display: 'flex', flexDirection: 'column', minHeight: 0 }}>
      <Box sx={{ display: 'flex', gap: 1, alignItems: 'center', flexWrap: 'wrap', mb: 1 }}>
        <TextField select size="small" label="范围" value={scope} onChange={e => setScope(e.target.value)} sx={{ minWidth: 140 }}>
          <MenuItem value="待审">待审（{counts.待审}）</MenuItem>
          <MenuItem value="候选">候选（{counts.候选}）</MenuItem>
          {['无依据', '依据弱', '有依据', '全部'].map(s => <MenuItem key={s} value={s}>{s}</MenuItem>)}
        </TextField>
        <TextField size="small" label="按节点过滤" value={q} onChange={e => setQ(e.target.value)} />
        <Typography variant="caption" color="text.secondary">
          待审 = 候选边，加上没有可用依据、也没被人批准过的存量边；候选在前，无依据其次。
        </Typography>
      </Box>
      {msg && <Alert severity={msg.ok ? 'success' : 'error'} sx={{ mb: 1 }} onClose={() => setMsg(null)}>{msg.message}</Alert>}
      <Box sx={{ overflow: 'auto', flex: 1 }}>
        {shown.slice(0, 300).map(e => (
          <Box key={`${e.source}|${e.type}|${e.target}`} sx={{ display: 'flex', alignItems: 'center', gap: 1, py: 0.75, borderBottom: 1, borderColor: 'divider' }}>
            <Typography variant="body2" sx={{ flex: 1, minWidth: 0 }} noWrap>
              {e.source} <b>—{e.type}→</b> {e.target}
            </Typography>
            {e.candidate && <Chip size="small" label="候选" variant="outlined" />}
            {e.approved && <Chip size="small" label="已批准" variant="outlined" color="success" />}
            <Chip size="small" label={e.support} color={SUPPORT_COLOR[e.support]} variant="outlined" />
            {e.claims.slice(0, 3).map(id => <Chip key={id} size="small" label={id} onClick={() => openClaim(id)} />)}
            <Button size="small" onClick={() => { setAct({ e, action: 'approve' }); setReason(''); }}>批准</Button>
            <Button size="small" color="error" onClick={() => { setAct({ e, action: 'reject' }); setReason(''); }}>退役</Button>
          </Box>
        ))}
      </Box>
      <Dialog open={!!act} onClose={() => setAct(null)} fullWidth maxWidth="sm">
        <DialogTitle>{act?.action === 'approve' ? '批准这条边' : '退役这条边（删掉关联行）'}</DialogTitle>
        <DialogContent>
          <Typography variant="body2" sx={{ mb: 2 }}>{act?.e.source} —{act?.e.type}→ {act?.e.target}</Typography>
          <TextField autoFocus fullWidth label="理由（必填，记进起点节点的修改记录）" value={reason} onChange={e => setReason(e.target.value)} />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setAct(null)}>取消</Button>
          <Button variant="contained" disabled={!reason.trim()} onClick={() => {
            if (!act) return;
            api<{ ok: boolean; message: string }>('/edge', { source: act.e.source, type: act.e.type, target: act.e.target, action: act.action, reason })
              .then(r => { setMsg(r); setAct(null); if (r.ok) load(); });
          }}>确定</Button>
        </DialogActions>
      </Dialog>
    </Paper>
  );
}

// ---------------------------------------------------------------- 风险备注

function RisksTab({ openClaim }: { openClaim: (id: string) => void }) {
  const [rows, setRows] = useState<RiskRow[] | null>(null);
  const [kind, setKind] = useState('');
  useEffect(() => { api<RiskRow[]>('/risks').then(setRows); }, []);
  if (!rows) return <CircularProgress size={20} />;
  const kinds = new Map<string, number>();
  rows.forEach(r => r.notes.forEach(n => { const k = n.split('，')[0]; kinds.set(k, (kinds.get(k) ?? 0) + 1); }));
  // 只有推断的设计主张数量大、也是预期内的，默认不混进「需要人看」里，单独一个筛选项
  const DESIGN = '只有推断的设计主张';
  const urgent = rows.filter(r => r.notes.some(n => !n.startsWith(DESIGN)));
  const shown = kind ? rows.filter(r => r.notes.some(n => n.startsWith(kind))) : urgent;
  return (
    <Paper variant="outlined" sx={{ p: 2, height: '100%', display: 'flex', flexDirection: 'column', minHeight: 0 }}>
      <Typography variant="body2" color="text.secondary" sx={{ mb: 1 }}>
        等级只说明有没有证据，不说明对不对。下面这些按证据项现算，提示人最后看一眼内容；备注不改等级，也不写进文件。
      </Typography>
      <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap', mb: 1 }}>
        <Chip label={`需要人看（${urgent.length}）`} color={kind ? 'default' : 'primary'} onClick={() => setKind('')} />
        {[...kinds].sort(([a], [b]) => Number(a === DESIGN) - Number(b === DESIGN)).map(([k, n]) => <Chip key={k} label={`${k}（${n}）`} color={kind === k ? 'primary' : 'default'} onClick={() => setKind(k)} />)}
      </Box>
      <List dense sx={{ overflow: 'auto', flex: 1 }}>
        {shown.slice(0, 300).map(r => (
          <ListItemButton key={r.id} onClick={() => openClaim(r.id)}>
            <ListItemText primary={r.statement} secondary={`${r.id} · ${r.grade} · ${r.notes.join('；')}`}
              slotProps={{ primary: { noWrap: true, sx: { fontSize: 14 } } }} />
          </ListItemButton>
        ))}
      </List>
    </Paper>
  );
}

// ---------------------------------------------------------------- page

export default function MaintainPage() {
  const [health, setHealth] = useState<'checking' | 'ok' | 'down'>('checking');
  const [tab, setTab] = useState('claims');
  const [claims, setClaims] = useState<ClaimRow[]>([]);
  const [selected, setSelected] = useState<string | null>(null);
  const reload = useCallback(() => { api<ClaimRow[]>('/claims').then(setClaims); }, []);
  useEffect(() => {
    api<{ ok: boolean }>('/health').then(() => { setHealth('ok'); reload(); }).catch(() => setHealth('down'));
  }, [reload]);
  const openClaim = (id: string) => { setSelected(id); setTab('claims'); };

  if (health === 'checking') return <Box sx={{ p: 3 }}><CircularProgress size={20} /></Box>;
  if (health === 'down') return (
    <Box sx={{ p: 3, maxWidth: 720 }}>
      <Alert severity="info">
        维护界面要连本机的写入服务。在仓库根目录运行 <code>python3 wiki/scripts/maintain-server.py</code>，再刷新这一页。
      </Alert>
    </Box>
  );
  return (
    <Box sx={{ display: 'flex', flexDirection: 'column', flex: 1, minHeight: 0, p: 2, gap: 1.5, bgcolor: '#fafafa' }}>
      <Tabs value={tab} onChange={(_, v) => setTab(v)} sx={{ minHeight: 36, '& .MuiTab-root': { minHeight: 36 } }}>
        <Tab value="claims" label={`Claim（${claims.length}）`} />
        <Tab value="edges" label="关系审批" />
        <Tab value="risks" label="风险备注" />
      </Tabs>
      <Box sx={{ flex: 1, minHeight: 0 }}>
        {tab === 'claims' && <ClaimsTab claims={claims} selected={selected} setSelected={setSelected} reload={reload} />}
        {tab === 'edges' && <EdgesTab openClaim={openClaim} />}
        {tab === 'risks' && <RisksTab openClaim={openClaim} />}
      </Box>
    </Box>
  );
}
