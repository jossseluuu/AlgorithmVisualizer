export default function SpeedSlider({ speed, onSpeedChange, min = 20, max = 1000, label = 'Speed' }) {
  const displayMs = speed;
  const displayLabel = speed <= 50 ? 'Fast' : speed <= 200 ? 'Medium' : 'Slow';

  return (
    <div className="speed-row">
      <div className="speed-label-row">
        <span>{label}</span>
        <span className="speed-value">{displayLabel} ({displayMs}ms)</span>
      </div>
      <input
        type="range"
        className="slider"
        min={min}
        max={max}
        value={speed}
        onChange={e => onSpeedChange(Number(e.target.value))}
      />
    </div>
  );
}
