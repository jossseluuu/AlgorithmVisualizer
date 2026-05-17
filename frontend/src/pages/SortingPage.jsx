import { useSortingVisualizer } from '../hooks/useSortingVisualizer';
import ControlPanel from '../components/layout/ControlPanel';
import SortingCanvas from '../components/sorting/SortingCanvas';
import AlgoSelector from '../components/ui/AlgoSelector';
import SpeedSlider from '../components/ui/SpeedSlider';
import ControlButtons from '../components/ui/ControlButtons';
import EduPanel from '../components/ui/EduPanel';
import ColorLegend from '../components/ui/ColorLegend';

const ALGORITHMS = [
  { id: 'bubble_sort',    name: 'Bubble Sort',    time: 'O(n²)' },
  { id: 'selection_sort', name: 'Selection Sort', time: 'O(n²)' },
  { id: 'insertion_sort', name: 'Insertion Sort', time: 'O(n²)' },
  { id: 'merge_sort',     name: 'Merge Sort',     time: 'O(n log n)' },
  { id: 'quick_sort',     name: 'Quick Sort',     time: 'O(n log n)' },
  { id: 'heap_sort',      name: 'Heap Sort',      time: 'O(n log n)' },
  { id: 'shell_sort',     name: 'Shell Sort',     time: 'O(n log² n)' },
];

export default function SortingPage() {
  const viz = useSortingVisualizer();

  return (
    <div className="main-area">
      <div className="canvas-area">
        <div className="canvas-wrapper" style={{ position: 'relative' }}>
          <SortingCanvas array={viz.array} snapshot={viz.currentSnapshot} />
          {viz.isLoading && <div className="loading-overlay">Computing snapshots…</div>}
        </div>
      </div>

      <ControlPanel>
        <div className="panel-section">
          <div className="panel-label">Algorithm</div>
          <AlgoSelector
            algorithms={ALGORITHMS}
            selected={viz.algorithm}
            onSelect={id => { viz.setAlgorithm(id); viz.generateArray(); }}
          />
        </div>

        <div className="panel-section">
          <div className="panel-label">Array Size</div>
          <div className="size-row">
            <div className="speed-label-row">
              <span>Size</span>
              <span className="speed-value">{viz.arraySize}</span>
            </div>
            <input
              type="range" className="slider"
              min={10} max={120} value={viz.arraySize}
              onChange={e => viz.setArraySize(Number(e.target.value))}
            />
          </div>
          <SpeedSlider speed={viz.speed} onSpeedChange={viz.setSpeed} min={20} max={500} />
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
          <ColorLegend type="sorting" />
        </div>
      </ControlPanel>
    </div>
  );
}
