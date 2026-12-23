import { createTheme } from '@mui/material/styles';

export const NODE_COLORS: Record<string, string> = {
  concept: '#4A90D9',
  method: '#50C878',
  decision: '#FF8C42',
};

export const RELATION_COLORS: Record<string, string> = {
  implements: '#E74C3C',
  grounds: '#9B59B6',
  extends: '#3498DB',
  constrains: '#E67E22',
  contrasts: '#1ABC9C',
  'part-of': '#F39C12',
  uses: '#2ECC71',
  produces: '#8E44AD',
  addresses: '#16A085',
  'is-a': '#E84393',
  'belongs-to': '#34495E',
  untyped: '#95A5A6',
};

// Claim 等级（由 wiki/scripts/claim_scoring.py 按证据项计算，见 wiki/_scoring.md），从低到高
export const GRADES = ['待验证', '可用', '已验证'] as const;
export const GRADE_COLORS: Record<string, string> = {
  待验证: '#ffb74d',
  可用: '#4A90D9',
  已验证: '#43a047',
};
export const GRADE_MUI: Record<string, 'warning' | 'primary' | 'success'> = { 待验证: 'warning', 可用: 'primary', 已验证: 'success' };

// 边的依据强弱（export-graph.py 按指向这条边的 Claim 等级算出）
export const SUPPORT_LEVELS = ['有依据', '依据弱', '无依据'] as const;

export const NODE_SIZE_MIN = 4;
export const NODE_SIZE_MAX = 20;

export function getNodeSize(claimsCount: number, minCount: number, maxCount: number): number {
  if (maxCount === minCount) return (NODE_SIZE_MIN + NODE_SIZE_MAX) / 2;
  const ratio = (claimsCount - minCount) / (maxCount - minCount);
  return NODE_SIZE_MIN + ratio * (NODE_SIZE_MAX - NODE_SIZE_MIN);
}

export const NODE_TYPE_LABELS: Record<string, string> = {
  concept: '概念',
  method: '方法',
  decision: '决策',
};

export const RELATION_TYPE_LABELS: Record<string, string> = {
  implements: '实现',
  grounds: '基础',
  extends: '扩展',
  constrains: '约束',
  contrasts: '对比',
  'part-of': '部分',
  uses: '使用',
  produces: '产出',
  addresses: '解决',
  'is-a': '是一种',
  'belongs-to': '归属',
  untyped: '未分类',
};

const FONT_FAMILY = [
  '-apple-system',
  'BlinkMacSystemFont',
  '"Segoe UI"',
  'Roboto',
  '"Noto Sans SC"',
  'sans-serif',
].join(',');

export const theme = createTheme({
  palette: {
    primary: { main: '#1a237e' },
    secondary: { main: '#ff8c42' },
    background: { default: '#fafafa' },
  },
  typography: { fontFamily: FONT_FAMILY },
});

// 星空模式下图谱区域（面板、图例）用的深色主题
export const galaxyTheme = createTheme({
  palette: {
    mode: 'dark',
    primary: { main: '#8ab4ff' },
    secondary: { main: '#ff8c42' },
    background: { default: '#04050a', paper: 'rgba(12,15,26,0.9)' },
  },
  typography: { fontFamily: FONT_FAMILY },
  components: {
    MuiDrawer: {
      styleOverrides: {
        paper: { backdropFilter: 'blur(10px)', borderLeft: '1px solid rgba(138,180,255,0.15)' },
      },
    },
  },
});
