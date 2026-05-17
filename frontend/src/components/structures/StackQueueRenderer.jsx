const NODE_COLORS = {
  default:  { fill: '#E8F4FF', stroke: '#5BA4E8', text: '#1C1C1A' },
  active:   { fill: '#FFF3CD', stroke: '#D4A820', text: '#1C1C1A' },
  found:    { fill: '#E4F5EC', stroke: '#3DAB6A', text: '#1C1C1A' },
  deleted:  { fill: '#FFE4E4', stroke: '#D45050', text: '#D45050' },
};

const BOX_W = 60;
const BOX_H = 40;

export default function StackQueueRenderer({ snapshot, width = 900, height = 400 }) {
  if (!snapshot || !snapshot.nodes?.length) {
    const label = snapshot?.structure === 'queue' ? 'Enqueue a value to begin' : 'Push a value to begin';
    return (
      <svg width="100%" viewBox={`0 0 ${width} ${height}`} style={{ background: '#FFFFFF', borderRadius: '8px' }}>
        <text x={width / 2} y={height / 2} textAnchor="middle" dominantBaseline="central"
          fontSize="13" fontFamily="JetBrains Mono, monospace" fill="#BBBBBB">
          {label}
        </text>
      </svg>
    );
  }

  const { nodes, structure } = snapshot;
  const isStack = structure === 'stack';

  return (
    <svg
      width="100%"
      viewBox={`0 0 ${width} ${height}`}
      style={{ background: '#FFFFFF', borderRadius: '8px' }}
      aria-label={`${structure} visualization`}
    >
      {/* Label */}
      <text x={width / 2} y={30} textAnchor="middle" fontSize="11"
        fontFamily="JetBrains Mono, monospace" fill="#888884">
        {isStack ? '↑ TOP' : 'FRONT →'}
      </text>

      {nodes.map((node, i) => {
        const scheme = NODE_COLORS[node.state] ?? NODE_COLORS.default;
        const x = node.x - BOX_W / 2;
        const y = node.y - BOX_H / 2;
        return (
          <g key={node.id}>
            <rect x={x} y={y} width={BOX_W} height={BOX_H}
              rx={6} ry={6}
              fill={scheme.fill} stroke={scheme.stroke} strokeWidth={1.5} />
            <text x={node.x} y={node.y}
              textAnchor="middle" dominantBaseline="central"
              fontSize="13" fontFamily="JetBrains Mono, monospace"
              fontWeight="500" fill={scheme.text}>
              {node.value}
            </text>
          </g>
        );
      })}

      {/* Pointer labels */}
      {isStack && nodes.length > 0 && (
        <text
          x={nodes[nodes.length - 1].x + BOX_W / 2 + 8}
          y={nodes[nodes.length - 1].y}
          fontSize="11" fontFamily="JetBrains Mono, monospace" fill="#888884"
          dominantBaseline="central">
          ← top
        </text>
      )}
      {!isStack && nodes.length > 0 && (
        <>
          <text x={nodes[0].x - BOX_W / 2 - 8} y={nodes[0].y}
            fontSize="11" fontFamily="JetBrains Mono, monospace" fill="#888884"
            dominantBaseline="central" textAnchor="end">
            front
          </text>
          <text x={nodes[nodes.length - 1].x + BOX_W / 2 + 8}
            y={nodes[nodes.length - 1].y}
            fontSize="11" fontFamily="JetBrains Mono, monospace" fill="#888884"
            dominantBaseline="central">
            rear
          </text>
        </>
      )}
    </svg>
  );
}
