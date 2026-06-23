const SORTING_LEGEND = [
  { fill: '#E8F4FF', border: '#5BA4E8', label: 'Default' },
  { fill: '#FFF3CD', border: '#D4A820', label: 'Comparing' },
  { fill: '#FFE4E4', border: '#D45050', label: 'Swapping' },
  { fill: '#E4F5EC', border: '#3DAB6A', label: 'Sorted' },
  { fill: '#F0E8FF', border: '#9060D0', label: 'Pivot' },
];

const PATH_LEGEND = [
  { fill: '#FFFFFF',   border: '#DDDDD8', label: 'Empty' },
  { fill: '#2C2C2A',   border: '#2C2C2A', label: 'Wall' },
  { fill: '#E4F5EC',   border: '#3DAB6A', label: 'Start' },
  { fill: '#FFE4E4',   border: '#D45050', label: 'End' },
  { fill: '#F0E8FF',   border: '#C4A0F0', label: 'Visited' },
  { fill: '#FFF0E4',   border: '#F5B880', label: 'Frontier' },
  { fill: '#FFF3CD',   border: '#D4A820', label: 'Path' },
];

const STRUCTURE_LEGEND = [
  { fill: '#E8F4FF', border: '#5BA4E8', label: 'Default' },
  { fill: '#FFF3CD', border: '#D4A820', label: 'Active' },
  { fill: '#E4F5EC', border: '#3DAB6A', label: 'Found' },
  { fill: '#FFE4E4', border: '#D45050', label: 'Deleted' },
];

const SEARCHING_LEGEND = [
  { fill: '#E8F4FF', border: '#5BA4E8', label: 'Default' },
  { fill: '#FFF3CD', border: '#D4A820', label: 'Current / Comparing' },
  { fill: '#FFE4E4', border: '#D45050', label: 'Mid (Binary Search)' },
  { fill: '#F0E8FF', border: '#9060D0', label: 'Search Range' },
  { fill: '#F5F5F0', border: '#C8C8C0', label: 'Excluded' },
  { fill: '#E4F5EC', border: '#3DAB6A', label: 'Found' },
];

const LEGENDS = {
  sorting:    SORTING_LEGEND,
  pathfinding: PATH_LEGEND,
  structures:  STRUCTURE_LEGEND,
  searching:   SEARCHING_LEGEND,
};

export default function ColorLegend({ type }) {
  const items = LEGENDS[type] ?? SORTING_LEGEND;
  return (
    <div className="legend">
      {items.map(item => (
        <div key={item.label} className="legend-item">
          <div
            className="legend-swatch"
            style={{
              background:   item.fill,
              border:       `1px solid ${item.border}`,
            }}
          />
          <span>{item.label}</span>
        </div>
      ))}
    </div>
  );
}
