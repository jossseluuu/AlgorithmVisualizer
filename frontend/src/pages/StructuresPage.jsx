import { useStructureVisualizer } from '../hooks/useStructureVisualizer';
import ControlPanel from '../components/layout/ControlPanel';
import StructureCanvas from '../components/structures/StructureCanvas';
import SpeedSlider from '../components/ui/SpeedSlider';
import ControlButtons from '../components/ui/ControlButtons';
import EduPanel from '../components/ui/EduPanel';
import ColorLegend from '../components/ui/ColorLegend';

const STRUCTURES = [
  { id: 'bst',   name: 'BST',        ops: ['insert', 'search', 'delete', 'inorder'] },
  { id: 'heap',  name: 'Heap',       ops: ['insert', 'extract', 'heapify'] },
  { id: 'trie',  name: 'Trie',       ops: ['insert', 'search', 'delete', 'autocomplete'] },
  { id: 'stack', name: 'Stack',      ops: ['push', 'pop', 'peek'] },
  { id: 'queue', name: 'Queue',      ops: ['enqueue', 'dequeue', 'peek'] },
];

const NEEDS_WORD  = new Set(['trie']);
const NEEDS_VALUE = new Set(['bst', 'heap', 'stack', 'queue']);

export default function StructuresPage() {
  const viz = useStructureVisualizer();

  const currentStruct = STRUCTURES.find(s => s.id === viz.structure);
  const isWord = NEEDS_WORD.has(viz.structure);
  const needsInput = NEEDS_VALUE.has(viz.structure) || isWord;
  const inputOps = new Set(['insert', 'push', 'enqueue', 'delete', 'search']);
  const showInput = inputOps.has(viz.operation) || isWord;

  return (
    <div className="main-area">
      <div className="canvas-area">
        <div className="canvas-wrapper" style={{ position: 'relative' }}>
          <StructureCanvas structure={viz.structure} snapshot={viz.currentSnapshot} />
          {viz.isLoading && <div className="loading-overlay">Computing…</div>}
        </div>
      </div>

      <ControlPanel>
        <div className="panel-section">
          <div className="panel-label">Structure</div>
          <div className="algo-list">
            {STRUCTURES.map(s => (
              <button
                key={s.id}
                className={`algo-item${viz.structure === s.id ? ' active' : ''}`}
                onClick={() => { viz.setStructure(s.id); viz.setOperation(s.ops[0]); }}
              >
                {s.name}
              </button>
            ))}
          </div>
        </div>

        {viz.structure === 'heap' && (
          <div className="panel-section">
            <div className="panel-label">Heap Type</div>
            <div className="ctrl-row">
              {['min', 'max'].map(t => (
                <button
                  key={t}
                  className={`ctrl-btn${viz.heapType === t ? ' primary' : ''}`}
                  onClick={() => viz.setHeapType(t)}
                >
                  {t === 'min' ? 'Min Heap' : 'Max Heap'}
                </button>
              ))}
            </div>
          </div>
        )}

        <div className="panel-section">
          <div className="panel-label">Operation</div>
          <div className="algo-list">
            {currentStruct?.ops.map(op => (
              <button
                key={op}
                className={`algo-item${viz.operation === op ? ' active' : ''}`}
                onClick={() => viz.setOperation(op)}
              >
                {op}
              </button>
            ))}
          </div>
        </div>

        {showInput && (
          <div className="panel-section">
            <div className="panel-label">{isWord ? 'Word' : 'Value'}</div>
            <input
              className="text-input"
              type={isWord ? 'text' : 'number'}
              placeholder={isWord ? 'e.g. hello' : 'e.g. 42'}
              value={viz.inputValue}
              onChange={e => viz.setInputValue(e.target.value)}
              onKeyDown={e => e.key === 'Enter' && viz.run()}
            />
          </div>
        )}

        <div className="panel-section">
          <div className="panel-label">Speed</div>
          <SpeedSlider speed={viz.speed} onSpeedChange={viz.setSpeed} min={100} max={2000} />
        </div>

        <div className="panel-section">
          <div className="panel-label">Controls</div>
          <ControlButtons
            onRun={viz.run}
            runLabel="Execute"
            onPlay={viz.play}
            onPause={viz.pause}
            onStep={viz.step}
            onReset={viz.reset}
            isPlaying={viz.isPlaying}
            isLoading={viz.isLoading}
            isFinished={viz.isFinished}
            hasSnapshots={viz.snapshots.length > 0}
            hasInput={!showInput || viz.inputValue !== ''}
          />
          <button
            className="ctrl-btn"
            style={{ marginTop: 6, width: '100%' }}
            onClick={viz.clearStructure}
            disabled={viz.isPlaying}
          >
            Clear Structure
          </button>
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
          <ColorLegend type="structures" />
        </div>
      </ControlPanel>
    </div>
  );
}
