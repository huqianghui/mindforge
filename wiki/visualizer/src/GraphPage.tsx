import { useState, useCallback } from 'react';
import Box from '@mui/material/Box';
import CircularProgress from '@mui/material/CircularProgress';
import Typography from '@mui/material/Typography';
import { ThemeProvider } from '@mui/material/styles';
import { useGraphData } from './hooks/useGraphData';
import FilterBar, { type ViewMode } from './components/FilterBar';
import GraphViewer from './components/GraphViewer';
import GalaxyViewer from './components/GalaxyViewer';
import NodePanel from './components/NodePanel';
import Legend from './components/Legend';
import type { GraphNode } from './types';
import { theme, galaxyTheme } from './theme';

const VIEW_MODE_KEY = 'mindforge.graph.viewMode';

function loadViewMode(): ViewMode {
  try {
    return localStorage.getItem(VIEW_MODE_KEY) === 'flat' ? 'flat' : 'galaxy';
  } catch {
    return 'galaxy';
  }
}

export default function GraphPage() {
  const {
    graphData,
    allNodes,
    allLinks,
    stats,
    loading,
    activeNodeTypes,
    toggleNodeType,
    activeRelationTypes,
    toggleRelationType,
  } = useGraphData();

  const [selectedNode, setSelectedNode] = useState<GraphNode | null>(null);
  const [focusNodeId, setFocusNodeId] = useState<string | null>(null);
  const [viewMode, setViewMode] = useState<ViewMode>(loadViewMode);

  const handleViewModeChange = useCallback((mode: ViewMode) => {
    setViewMode(mode);
    try {
      localStorage.setItem(VIEW_MODE_KEY, mode);
    } catch {
      // 存不了就只在本次会话生效
    }
  }, []);

  const handleNodeClick = useCallback((node: GraphNode) => {
    setSelectedNode(node);
  }, []);

  const handleClosePanel = useCallback(() => {
    setSelectedNode(null);
  }, []);

  const handleSearchSelect = useCallback((nodeId: string) => {
    setFocusNodeId(nodeId);
  }, []);

  const handleFocusHandled = useCallback(() => {
    setFocusNodeId(null);
  }, []);

  const handleNavigate = useCallback(
    (nodeId: string) => {
      const node = graphData.nodes.find((n) => n.id === nodeId);
      if (node) {
        setSelectedNode(node);
        setFocusNodeId(nodeId);
      }
    },
    [graphData.nodes]
  );

  if (loading) {
    return (
        <Box
          sx={{
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            justifyContent: 'center',
            flex: 1,
            gap: 2,
          }}
        >
          <CircularProgress />
          <Typography>加载知识图谱数据...</Typography>
        </Box>
    );
  }

  return (
      <Box sx={{ display: 'flex', flexDirection: 'column', flex: 1, overflow: 'hidden' }}>
        <FilterBar
          stats={stats}
          allNodes={allNodes}
          activeNodeTypes={activeNodeTypes}
          toggleNodeType={toggleNodeType}
          activeRelationTypes={activeRelationTypes}
          toggleRelationType={toggleRelationType}
          onSearchSelect={handleSearchSelect}
          viewMode={viewMode}
          onViewModeChange={handleViewModeChange}
        />
        <ThemeProvider theme={viewMode === 'galaxy' ? galaxyTheme : theme}>
          <Box sx={{ display: 'flex', flex: 1, position: 'relative', overflow: 'hidden' }}>
            {viewMode === 'galaxy' ? (
              <GalaxyViewer
                graphData={graphData}
                selectedNode={selectedNode}
                onNodeClick={handleNodeClick}
                focusNodeId={focusNodeId}
                onFocusHandled={handleFocusHandled}
                panelOpen={!!selectedNode}
              />
            ) : (
              <GraphViewer
                graphData={graphData}
                selectedNode={selectedNode}
                onNodeClick={handleNodeClick}
                focusNodeId={focusNodeId}
                onFocusHandled={handleFocusHandled}
                panelOpen={!!selectedNode}
              />
            )}
            <Legend />
            <NodePanel
              node={selectedNode}
              allLinks={allLinks}
              onClose={handleClosePanel}
              onNavigate={handleNavigate}
            />
          </Box>
        </ThemeProvider>
      </Box>
  );
}
