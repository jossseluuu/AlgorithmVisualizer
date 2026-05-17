import { usePathfindingVisualizer } from '../hooks/usePathfindingVisualizer';
import ControlPanel from '../components/layout/ControlPanel';
import PathfindingCanvas from '../components/pathfinding/PathfindingCanvas';
import AlgoSelector from '../components/ui/AlgoSelector';
import SpeedSlider from '../components/ui/SpeedSlider';
import ControlButtons from '../components/ui/ControlButtons';
import EduPanel from '../components/ui/EduPanel';
import ColorLegend from '../components/ui/ColorLegend';

const ALGORITHMS = [
  { id: 'bfs',      name: 'BFS',            time: 'O(V+E)' },
  { id: 'dfs',      name: 'DFS',            time: 'O(V+E)' },
  { id: 'dijkstra', name: 'Dijkstra',       time: 'O((V+E) log V)' },
  { id: 'a_star',   name: 'A* (Manhattan)', time: 'O((V+E) log V)' },
];

export default function PathfindingPage() {
  const viz = usePathfindingVisualizer();

  return (
    <div className="main-area">
      <div className="canvas-area">
        <div className="canvas-wrapper" style={{ position: 'relative' }}>
          <PathfindingCanvas
            grid={viz.grid}
            start={viz.start}
            end={viz.end}
            snapshot={viz.currentSnapshot}
            rows={viz.rows}
            cols={viz.cols}
            onCellClick={viz.toggleCell}
          />
          {viz.isLoading && <div className="loading-overlay">Computing path…</div>}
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
          <div className="panel-label">Speed</div>
          <SpeedSlider speed={viz.speed} onSpeedChange={viz.setSpeed} min={10} max={300} />
        </div>

        <div className="panel-section">
          <div className="panel-label">Controls</div>
          <ControlButtons
            onRun={viz.run}
            runLabel="Find Path"
            onPlay={viz.play}
            onPause={viz.pause}
            onStep={viz.step}
            onReset={viz.reset}
            isPlaying={viz.isPlaying}
            isLoading={viz.isLoading}
            isFinished={viz.isFinished}
            hasSnapshots={viz.snapshots.length > 0}
            hasInput={true}
          />
          <button
            className="ctrl-btn"
            style={{ marginTop: 6, width: '100%' }}
            onClick={viz.resetGrid}
            disabled={viz.isPlaying}
          >
            Clear Grid
          </button>
          {viz.snapshots.length > 0 && (
            <div className="progress-bar" style={{ marginTop: 8 }}>
              <div className="progress-fill" style={{ width: `${viz.progress}%` }} />
            </div>
          )}
        </div>

        <div className="panel-section">
          <div className="panel-label">Draw Mode</div>
          <div className="ctrl-row">
            {['wall', 'start', 'end'].map(mode => (
              <button
                key={mode}
                className={`ctrl-btn${viz.drawMode === mode ? ' primary' : ''}`}
                onClick={() => viz.setDrawMode(mode)}
              >
                {mode.charAt(0).toUpperCase() + mode.slice(1)}
              </button>
            ))}
          </div>
          <p style={{ fontSize: 11, color: 'var(--color-ghost)', marginTop: 6 }}>
            Click or drag on grid to draw
          </p>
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
          <ColorLegend type="pathfinding" />
        </div>
      </ControlPanel>
    </div>
  );
}
