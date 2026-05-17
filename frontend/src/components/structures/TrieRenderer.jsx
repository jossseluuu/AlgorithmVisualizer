const NODE_RADIUS = 22;

const NODE_COLORS = {
  default:  { fill: '#E8F4FF', stroke: '#5BA4E8', text: '#1C1C1A' },
  active:   { fill: '#FFF3CD', stroke: '#D4A820', text: '#1C1C1A' },
  found:    { fill: '#E4F5EC', stroke: '#3DAB6A', text: '#1C1C1A' },
  deleted:  { fill: '#FFE4E4', stroke: '#D45050', text: '#D45050' },
};

export default function TrieRenderer({ snapshot, width = 900, height = 500 }) {
  if (!snapshot || !snapshot.nodes?.length) {
    return (
      <svg width="100%" viewBox={`0 0 ${width} ${height}`} style={{ background: '#FFFFFF', borderRadius: '8px' }}>
        <text x={width / 2} y={height / 2} textAnchor="middle" dominantBaseline="central"
          fontSize="13" fontFamily="JetBrains Mono, monospace" fill="#BBBBBB">
          Insert a word to begin
        </text>
      </svg>
    );
  }

  const { nodes, edges, highlight_path } = snapshot;
  const highlightSet = new Set(highlight_path ?? []);

  return (
    <svg
      width="100%"
      viewBox={`0 0 ${width} ${height}`}
      style={{ background: '#FFFFFF', borderRadius: '8px' }}
      aria-label="Trie visualization"
    >
      {edges.map(({ from, to }, i) => {
        const fromNode = nodes.find(n => n.id === from);
        const toNode   = nodes.find(n => n.id === to);
        if (!fromNode || !toNode) return null;
        const isHL = highlightSet.has(from) && highlightSet.has(to);
        return (
          <line key={i}
            x1={fromNode.x} y1={fromNode.y}
            x2={toNode.x}   y2={toNode.y}
            stroke={isHL ? '#1C1C1A' : '#DDDDD8'}
            strokeWidth={isHL ? 2 : 1.5}
          />
        );
      })}
      {nodes.map(node => {
        const scheme = NODE_COLORS[node.state] ?? NODE_COLORS.default;
        const isEnd = node.is_end;
        return (
          <g key={node.id}>
            <circle cx={node.x} cy={node.y} r={NODE_RADIUS}
              fill={scheme.fill} stroke={scheme.stroke} strokeWidth={isEnd ? 2.5 : 1.5} />
            <text x={node.x} y={node.y}
              textAnchor="middle" dominantBaseline="central"
              fontSize="13" fontFamily="JetBrains Mono, monospace"
              fontWeight="600" fill={scheme.text}>
              {node.value}
            </text>
          </g>
        );
      })}
    </svg>
  );
}
