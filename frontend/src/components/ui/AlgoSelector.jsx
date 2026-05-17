export default function AlgoSelector({ algorithms, selected, onSelect }) {
  return (
    <div className="algo-list">
      {algorithms.map(algo => (
        <button
          key={algo.id}
          className={`algo-item${selected === algo.id ? ' active' : ''}`}
          onClick={() => onSelect(algo.id)}
        >
          <span>{algo.name}</span>
          <span className="algo-complexity">{algo.time}</span>
        </button>
      ))}
    </div>
  );
}
