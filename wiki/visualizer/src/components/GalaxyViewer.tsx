import { useRef, useCallback, useEffect, useMemo, useState } from 'react';
import ForceGraph3D, { type ForceGraphMethods } from 'react-force-graph-3d';
import * as THREE from 'three';
import { UnrealBloomPass } from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import { CSS2DRenderer, CSS2DObject } from 'three/examples/jsm/renderers/CSS2DRenderer.js';
import { forceCollide } from 'd3-force-3d';
import Box from '@mui/material/Box';
import type { GraphData, GraphNode, GraphLink } from '../types';
import { RELATION_COLORS } from '../theme';

// 星空模式：参考 Obsidian 插件 Galaxy View 的观感——深空底、远景星点与星云、辉光（bloom）、
// 轻微压扁成盘面的布局、空闲时缓慢巡航；数据与平面模式相同，边仍按关系类型上色。

interface GalaxyViewerProps {
  graphData: GraphData;
  selectedNode: GraphNode | null;
  onNodeClick: (node: GraphNode) => void;
  focusNodeId: string | null;
  onFocusHandled: () => void;
  panelOpen: boolean;
}

type Pos = { x?: number; y?: number; z?: number; vz?: number };
// three 没有类型声明（见 three.d.ts），这里只描述用到的 Sprite 字段
type Sprite = {
  position: { set: (x: number, y: number, z: number) => void };
  scale: { setScalar: (n: number) => void };
  material: { opacity: number; dispose: () => void };
};

const SPACE = '#04050a';
const SEL = '#FF4D7A';
const DIM_LINK = '#121725';
const LABEL_TOP_N = 14; // 未选中时只给论断最多的几个节点挂标签，避免满屏文字
const LABEL_TOP_N_NARROW = 5;

// 径向渐变贴图：节点光晕与星云共用
function radialTexture(stops: [number, string][]) {
  const c = document.createElement('canvas');
  c.width = c.height = 128;
  const g = c.getContext('2d')!;
  const grad = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  stops.forEach(([o, col]) => grad.addColorStop(o, col));
  g.fillStyle = grad;
  g.fillRect(0, 0, 128, 128);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function ringTexture() {
  const c = document.createElement('canvas');
  c.width = c.height = 128;
  const g = c.getContext('2d')!;
  g.strokeStyle = '#fff';
  g.lineWidth = 6;
  g.beginPath();
  g.arc(64, 64, 56, 0, Math.PI * 2);
  g.stroke();
  return new THREE.CanvasTexture(c);
}

const nodeRadius = (n: GraphNode) => Math.sqrt(n.val) * 1.3;

export default function GalaxyViewer({
  graphData,
  selectedNode,
  onNodeClick,
  focusNodeId,
  onFocusHandled,
  panelOpen,
}: GalaxyViewerProps) {
  const fgRef = useRef<ForceGraphMethods<GraphNode, GraphLink>>(undefined);
  const ringRef = useRef<{ sprite: Sprite; r: number } | null>(null);
  const [hoverNode, setHoverNode] = useState<GraphNode | null>(null);
  const [dimensions, setDimensions] = useState({ width: window.innerWidth, height: window.innerHeight - 64 });

  // 共享资源只建一次
  const shared = useMemo(
    () => ({
      sphere: new THREE.SphereGeometry(1, 20, 20),
      glow: radialTexture([
        [0, 'rgba(255,255,255,1)'],
        [0.25, 'rgba(255,255,255,0.45)'],
        [1, 'rgba(255,255,255,0)'],
      ]),
      ring: ringTexture(),
    }),
    []
  );
  const extraRenderers = useMemo(() => [new CSS2DRenderer()], []);

  useEffect(() => {
    const handleResize = () => {
      const w = panelOpen ? window.innerWidth - 350 : window.innerWidth;
      setDimensions({ width: w, height: window.innerHeight - 64 });
    };
    handleResize();
    window.addEventListener('resize', handleResize);
    return () => window.removeEventListener('resize', handleResize);
  }, [panelOpen]);

  // 场景：雾、远景星点、星云、辉光
  useEffect(() => {
    const fg = fgRef.current;
    if (!fg) return;
    const scene = fg.scene();
    scene.fog = new THREE.FogExp2(SPACE, 0.0007);

    const STAR_COUNT = 3500;
    const pos = new Float32Array(STAR_COUNT * 3);
    const col = new Float32Array(STAR_COUNT * 3);
    const tint = new THREE.Color();
    for (let i = 0; i < STAR_COUNT; i++) {
      const r = 1400 + Math.random() * 2600;
      const th = Math.random() * Math.PI * 2;
      const ph = Math.acos(2 * Math.random() - 1);
      pos[i * 3] = r * Math.sin(ph) * Math.cos(th);
      pos[i * 3 + 1] = r * Math.sin(ph) * Math.sin(th);
      pos[i * 3 + 2] = r * Math.cos(ph);
      tint.setHSL(0.55 + Math.random() * 0.15, 0.5, 0.75 + Math.random() * 0.25);
      col.set([tint.r, tint.g, tint.b], i * 3);
    }
    const starGeo = new THREE.BufferGeometry();
    starGeo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    starGeo.setAttribute('color', new THREE.BufferAttribute(col, 3));
    const starMat = new THREE.PointsMaterial({
      size: 3,
      vertexColors: true,
      transparent: true,
      opacity: 0.85,
      fog: false,
      depthWrite: false,
    });
    const stars = new THREE.Points(starGeo, starMat);
    scene.add(stars);

    const nebulae: Sprite[] = [];
    const nebulaColors = ['#3b4cca', '#7a3bd1', '#1f7a9a', '#a33b7a', '#2d5fd1'];
    nebulaColors.forEach((c, i) => {
      const m = new THREE.SpriteMaterial({
        map: shared.glow,
        color: c,
        transparent: true,
        opacity: 0.035,
        blending: THREE.AdditiveBlending,
        depthWrite: false,
        fog: false,
      });
      const s = new THREE.Sprite(m);
      const a = (i / nebulaColors.length) * Math.PI * 2;
      s.position.set(Math.cos(a) * 900, (Math.random() - 0.5) * 500, Math.sin(a) * 900 - 400);
      s.scale.setScalar(1400 + Math.random() * 800);
      scene.add(s);
      nebulae.push(s);
    });

    const composer = fg.postProcessingComposer();
    const bloom = new UnrealBloomPass(new THREE.Vector2(window.innerWidth, window.innerHeight), 0.7, 0.45, 0.2);
    composer.addPass(bloom);

    return () => {
      scene.remove(stars);
      starGeo.dispose();
      starMat.dispose();
      nebulae.forEach((s) => {
        scene.remove(s);
        s.material.dispose();
      });
      composer.removePass(bloom);
      scene.fog = null;
    };
  }, [shared]);

  // 力：沿用平面模式的局部斥力 + 防重叠，再把 z 轴轻轻压扁成盘面
  useEffect(() => {
    const fg = fgRef.current;
    if (!fg) return;
    const charge = fg.d3Force('charge') as { distanceMax?: (d: number) => void } | undefined;
    charge?.distanceMax?.(400);
    fg.d3Force(
      'collide',
      forceCollide((n: GraphNode) => nodeRadius(n) + 6).strength(0.9)
    );
    let nodes: (GraphNode & Pos)[] = [];
    const flatten = Object.assign(
      (alpha: number) => {
        nodes.forEach((n) => {
          n.vz = (n.vz ?? 0) - (n.z ?? 0) * 0.06 * alpha;
        });
      },
      { initialize: (ns: (GraphNode & Pos)[]) => (nodes = ns) }
    );
    // 不调 d3ReheatSimulation：3D 版首帧前布局尚未建立，提前 reheat 会让 tickFrame 读到空 layout；
    // graphData 变化时组件本身会重新加热
    fg.d3Force('flatten', flatten);
  }, [graphData]);

  // 巡航：未选中节点时缓慢自转
  useEffect(() => {
    const controls = fgRef.current?.controls() as { autoRotate?: boolean; autoRotateSpeed?: number } | undefined;
    if (!controls) return;
    controls.autoRotate = !selectedNode;
    controls.autoRotateSpeed = 0.35;
  }, [selectedNode]);

  const flyTo = useCallback((node: GraphNode & Pos) => {
    const fg = fgRef.current;
    if (!fg) return;
    const x = node.x ?? 0;
    const y = node.y ?? 0;
    const z = node.z ?? 0;
    const dist = Math.hypot(x, y, z) || 1;
    const ratio = 1 + 240 / dist;
    fg.cameraPosition({ x: x * ratio, y: y * ratio, z: z * ratio }, { x, y, z }, 1200);
  }, []);

  useEffect(() => {
    if (focusNodeId) {
      const node = graphData.nodes.find((n) => n.id === focusNodeId);
      if (node) {
        flyTo(node);
        onNodeClick(node);
      }
      onFocusHandled();
    }
  }, [focusNodeId, graphData.nodes, onNodeClick, onFocusHandled, flyTo]);

  // 选中节点的扩散波
  useEffect(() => {
    let raf = 0;
    const loop = () => {
      const ring = ringRef.current;
      if (ring) {
        const t = (Date.now() % 1400) / 1400;
        ring.sprite.scale.setScalar(ring.r * (2.6 + t * 4));
        ring.sprite.material.opacity = (1 - t) * 0.8;
      }
      raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);
    return () => cancelAnimationFrame(raf);
  }, []);

  const highlighted = useMemo(() => {
    const set = new Set<string>();
    const target = hoverNode || selectedNode;
    if (!target) return set;
    set.add(target.id);
    graphData.links.forEach((l) => {
      const src = typeof l.source === 'string' ? l.source : l.source.id;
      const tgt = typeof l.target === 'string' ? l.target : l.target.id;
      if (src === target.id) set.add(tgt);
      if (tgt === target.id) set.add(src);
    });
    return set;
  }, [hoverNode, selectedNode, graphData.links]);

  const topNodes = useMemo(() => {
    const sorted = [...graphData.nodes].sort((a, b) => b.claims_count - a.claims_count);
    const n = dimensions.width < 600 ? LABEL_TOP_N_NARROW : LABEL_TOP_N;
    return new Set(sorted.slice(0, n).map((node) => node.id));
  }, [graphData.nodes, dimensions.width]);

  const nodeThreeObject = useCallback(
    (node: GraphNode) => {
      const r = nodeRadius(node);
      const isSelected = selectedNode?.id === node.id;
      const active = highlighted.size === 0 || highlighted.has(node.id);
      const group = new THREE.Group();

      const core = new THREE.Mesh(
        shared.sphere,
        new THREE.MeshBasicMaterial({ color: node.color, transparent: true, opacity: active ? 1 : 0.18 })
      );
      core.scale.setScalar(r);
      group.add(core);

      const halo = new THREE.Sprite(
        new THREE.SpriteMaterial({
          map: shared.glow,
          color: isSelected ? SEL : node.color,
          transparent: true,
          opacity: active ? (isSelected ? 0.7 : 0.55) : 0.06,
          blending: THREE.AdditiveBlending,
          depthWrite: false,
        })
      );
      halo.scale.setScalar(r * 5);
      group.add(halo);

      if (isSelected) {
        const ring = new THREE.Sprite(
          new THREE.SpriteMaterial({
            map: shared.ring,
            color: SEL,
            transparent: true,
            blending: THREE.AdditiveBlending,
            depthWrite: false,
          })
        );
        group.add(ring);
        ringRef.current = { sprite: ring, r };
      }

      const showLabel = highlighted.size > 0 ? highlighted.has(node.id) : topNodes.has(node.id);
      if (showLabel) {
        const el = document.createElement('div');
        el.textContent = node.title;
        el.style.cssText = [
          'padding-top:' + Math.round(r * 2 + 10) + 'px',
          'font-size:' + (isSelected ? 14 : 12) + 'px',
          'font-weight:' + (isSelected ? 700 : 500),
          'color:' + (isSelected ? SEL : 'rgba(225,232,245,0.92)'),
          'text-shadow:0 0 6px rgba(0,0,0,0.9)',
          'white-space:nowrap',
          'pointer-events:none',
          'font-family:-apple-system,BlinkMacSystemFont,"Noto Sans SC",sans-serif',
        ].join(';');
        const label = new CSS2DObject(el);
        label.center.set(0.5, 0);
        group.add(label);
        // 标签是 DOM 元素：节点对象整体被替换时子对象收不到 removed 事件，要在外层清掉
        group.addEventListener('removed', () => el.remove());
      }
      return group;
    },
    [highlighted, selectedNode, topNodes, shared]
  );

  // 选中节点变化时清掉旧的扩散波引用（新的会在 nodeThreeObject 里登记）
  useEffect(() => {
    if (!selectedNode) ringRef.current = null;
  }, [selectedNode]);

  const linkActive = useCallback(
    (link: GraphLink) => {
      if (highlighted.size === 0) return true;
      const target = hoverNode || selectedNode;
      const src = typeof link.source === 'string' ? link.source : link.source.id;
      const tgt = typeof link.target === 'string' ? link.target : link.target.id;
      return src === target?.id || tgt === target?.id;
    },
    [highlighted, hoverNode, selectedNode]
  );

  // 3D 线段画不了虚线：候选边（无依据、未经人批准）一律用暗色，不发粒子，和平面模式的虚线对应
  const linkColor = useCallback(
    (link: GraphLink) =>
      linkActive(link) && !link.candidate ? RELATION_COLORS[link.relation_type] || RELATION_COLORS.untyped : DIM_LINK,
    [linkActive]
  );

  const focused = highlighted.size > 0;

  return (
    <Box sx={{ position: 'relative', flex: 1, bgcolor: SPACE }}>
      <ForceGraph3D
        ref={fgRef}
        width={dimensions.width}
        height={dimensions.height}
        graphData={graphData}
        nodeId="id"
        backgroundColor={SPACE}
        controlType="orbit"
        extraRenderers={extraRenderers}
        showNavInfo={false}
        nodeLabel={() => ''}
        nodeThreeObject={nodeThreeObject}
        linkColor={linkColor}
        linkOpacity={0.45}
        linkCurvature={0.18}
        linkDirectionalParticles={(l: GraphLink) => (focused && linkActive(l) && !l.candidate ? 3 : 0)}
        linkDirectionalParticleWidth={1.6}
        linkDirectionalParticleSpeed={0.006}
        linkDirectionalParticleColor={(l: GraphLink) => RELATION_COLORS[l.relation_type] || RELATION_COLORS.untyped}
        onNodeClick={(node) => {
          onNodeClick(node as GraphNode);
          flyTo(node as GraphNode & Pos);
        }}
        onNodeHover={(node) => {
          setHoverNode((node as GraphNode) || null);
          document.body.style.cursor = node ? 'pointer' : '';
        }}
        cooldownTicks={150}
        d3AlphaDecay={0.02}
        d3VelocityDecay={0.3}
      />
    </Box>
  );
}
