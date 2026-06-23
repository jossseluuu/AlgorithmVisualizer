import { useSearchingVisualizer } from '../hooks/useSearchingVisualizer';
import ControlPanel from '../components/layout/ControlPanel';
import SearchingCanvas from '../components/searching/SearchingCanvas';
import AlgoSelector from '../components/ui/AlgoSelector';
import SpeedSlider from '../components/ui/SpeedSlider';
import ControlButtons from '../components/ui/ControlButtons';
import EduPanel from '../components/ui/EduPanel';
import ColorLegend from '../components/ui/ColorLegend';

const ALGORITHMS = [
  { id: 'linear_search', name: 'Linear Search', time: 'O(n)' },
  { id: 'binary_search', name: 'Binary Search', time: 'O(log n)' },
];

export default function SearchingPage() {
  const viz = useSearchingVisualizer();

  return (
    <div className="main-area">
      <div className="canvas-area">
        <div className="canvas-wrapper" style={{ position: 'relative' }}>
          <SearchingCanvas array={viz.array} snapshot={viz.currentSnapshot} />
          {viz.isLoading && <div className="loading-overlay">Computing…</div>}
        </div>
      </div>

      <ControlPanel>
        <div className="panel-section">
          <div className="panel-label">Algorithm</div>
          <AlgoSelector
            algorithms={ALGORITHMS}
            selected={viz.algorithm}
            onSelect={id => { viz.setAlgorithm(id); viz.reset(); }}
          />
        </div>

        <div className="panel-section">
          <div className="panel-label">Target Value</div>
          <input
            type="number"
            className="value-input"
            placeholder="Enter number to find…"
            value={viz.target}
            onChange={e => viz.setTarget(e.target.value)}
            style={{ width: '100%', marginBottom: 8 }}
          />
          <div className="panel-label">Array Size</div>
          <div className="size-row">
            <div className="speed-label-row">
              <span>Size</span>
              <span className="speed-value">{viz.arraySize}</span>
            </div>
            <input
              type="range" className="slider"
              min={5} max={40} value={viz.arraySize}
              onChange={e => viz.setArraySize(Number(e.target.value))}
            />
          </div>
          <SpeedSlider speed={viz.speed} onSpeedChange={viz.setSpeed} min={50} max={800} />
        </div>

        <div className="panel-section">
          <div className="panel-label">Controls</div>
          <ControlButtons
            onGenerate={viz.generateArray}
            onPlay={viz.play}
            onPause={viz.pause}
            onStep={viz.step}
            onReset={viz.reset}
            isPlaying={viz.isPlaying}
            isLoading={viz.isLoading}
            isFinished={viz.isFinished}
            hasSnapshots={viz.snapshots.length > 0}
            hasInput={viz.array.length > 0}
          />
          {viz.error && (
            <p style={{ color: 'var(--color-red)', fontSize: 12, marginTop: 6 }}>{viz.error}</p>
          )}
          {viz.snapshots.length > 0 && (
            <div className="progress-bar" style={{ marginTop: 8 }}>
              <div className="progress-fill" style={{ width: `${viz.progress}%` }} />
            </div>
          )}
        </div>

        <div className="panel-section">
          <div className="panel-label">Info</div>
          <EduPanel
            metadata={viz.metadata}
            snapshot={viz.currentSnapshot}
            currentIdx={viz.currentIdx}
            totalSteps={viz.snapshots.length}
          />
        </div>

        <div className="panel-section">
          <div className="panel-label">Legend</div>
          <ColorLegend type="searching" />
        </div>
      </ControlPanel>
    </div>
  );
}
