export interface EvidenceItem {
  kind: string; // 官方文档 / 实验论文 / 本人实测 / 第三方文章 / 推断 ...
  date: string;
  stance: string; // 支持 / 限定 / 反对 / 旁证
  source: string;
  note: string;
}

export interface WikiClaim {
  id: string;
  statement: string;
  /** 由等级派生（0.5 / 0.75 / 0.9），只为兼容旧消费方；界面一律显示等级 */
  confidence: number;
  /** 待验证 / 可用 / 已验证，脚本按证据项计算 */
  grade: string;
  /** active / stale / conflicting / outdated */
  status: string;
  /** 产品与服务 / 实测经验 / 理论与方法 */
  time_class: string;
  last_verified: string;
  evidence_items: EvidenceItem[];
  source: string;
  first_seen: string;
  last_updated: string;
  evidence?: string;
}

export interface WikiNode {
  id: string;
  type: 'concept' | 'method' | 'decision';
  title: string;
  summary: string;
  tags: string[];
  category: string;
  method_type?: string | null;
  decision_status?: string | null;
  claims_count: number;
  /** 由等级派生的平均值，只为兼容；界面用 grade_counts */
  avg_confidence: number;
  grade_counts: Record<string, number>;
  claims: WikiClaim[];
}

export interface WikiLink {
  source: string;
  target: string;
  relation_type: string;
  description: string;
  /** 有依据 / 依据弱 / 无依据：指向这条边的 Claim 的等级 */
  support?: string;
  /** 指向这条边的 Claim id */
  evidence?: string[];
  /** 候选边：还没有依据也没有人工批准 */
  candidate?: boolean;
}

export interface WikiCategory {
  id: string;
  name: string;
  members: string[];
}

export interface WikiGraphStats {
  nodes: number;
  links: number;
  claims: number;
  categories: number;
}

export interface WikiGraph {
  generated_at: string;
  stats: WikiGraphStats;
  nodes: WikiNode[];
  links: WikiLink[];
  categories: WikiCategory[];
}

export interface GraphNode extends WikiNode {
  color: string;
  val: number;
}

export interface GraphLink {
  source: string | GraphNode;
  target: string | GraphNode;
  relation_type: string;
  description: string;
  color: string;
  /** 候选边：无依据也没有人工批准（_relations.md「候选边怎么演进」）；平面图画虚线、3D 图用暗色，查询时不走 */
  candidate?: boolean;
}

export interface GraphData {
  nodes: GraphNode[];
  links: GraphLink[];
}
