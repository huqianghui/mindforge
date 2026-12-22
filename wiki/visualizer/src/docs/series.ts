// 系列文章在导航里的显示规则：序号放最前面，后面只放主题。
// 标题写法：`系列名 系列 NN：主题`、`系列名系列十：主题`、`系列名 系列 03 补充：主题`。
// 序号统一显示成两位阿拉伯数字；同一目录里有多个系列时，序号后面带上系列名。

export interface SeriesTitle {
  series: string;
  num: number;
  supplement: boolean;
  topic: string;
  part?: string; // 分篇文章的“总览 / 上 / 中 / 下”
}

const CN: Record<string, number> = { 零: 0, 〇: 0, 一: 1, 二: 2, 两: 2, 三: 3, 四: 4, 五: 5, 六: 6, 七: 7, 八: 8, 九: 9 };

// 一~九十九的中文数字（十、十一、二十、二十三）
function cnToInt(s: string): number | null {
  if (/^\d+$/.test(s)) return Number(s);
  if (s.length === 1 && s in CN) return CN[s];
  const m = /^([一二三四五六七八九])?十([一二三四五六七八九])?$/.exec(s);
  if (m) return (m[1] ? CN[m[1]] : 1) * 10 + (m[2] ? CN[m[2]] : 0);
  return null;
}

// “系列”之外，“使用笔记二：”这种写法也算系列
const RE = /^(.+?)\s*(?:系列|使用笔记)\s*(\d+|[零〇一二两三四五六七八九十]+)\s*(补充)?\s*[：:]\s*(.+)$/;
// 分篇写在末尾的文章（论文阅读的 `（0）` 总览、`（1）（2）（3）`）：分篇当序号，论文名当系列名。
// 旧写法（总览、上、中、下）也认，按这个顺序排
const PARTS = ['总览', '上', '中', '下'];
const PART_RE = /^(.+?)\s*（(\d{1,2}|总览|上|中|下)）$/;

export function parseSeries(title: string): SeriesTitle | null {
  const t = title.trim();
  const m = RE.exec(t);
  if (m) {
    const num = cnToInt(m[2]);
    if (num !== null) return { series: m[1].trim(), num, supplement: !!m[3], topic: m[4].trim() };
  }
  const p = PART_RE.exec(t);
  if (p) {
    const series = p[1].replace(/^论文(阅读|精读|解读|初读)[：:]\s*/, '').trim();
    const num = /^\d+$/.test(p[2]) ? Number(p[2]) : PARTS.indexOf(p[2]);
    const part = /^\d+$/.test(p[2]) ? String(num).padStart(2, '0') : p[2];
    return { series, num, supplement: false, topic: series, part };
  }
  return null;
}

export const seriesNumber = (s: SeriesTitle) =>
  s.part ?? `${String(s.num).padStart(2, '0')}${s.supplement ? ' 补' : ''}`;

// 同一目录内的排序：非系列文章在前（按标题），系列文章按系列名、序号、补充篇在正篇之后
export function compareDocs(a: { title: string }, b: { title: string }): number {
  const sa = parseSeries(a.title), sb = parseSeries(b.title);
  if (!sa || !sb) {
    if (sa) return 1;
    if (sb) return -1;
    return a.title.localeCompare(b.title, 'zh');
  }
  if (sa.series !== sb.series) return sa.series.localeCompare(sb.series, 'zh');
  if (sa.num !== sb.num) return sa.num - sb.num;
  return Number(sa.supplement) - Number(sb.supplement);
}
