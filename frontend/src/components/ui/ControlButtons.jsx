export default function ControlButtons({
  onGenerate, onRun, onPlay, onPause, onStep, onReset,
  isPlaying, isLoading, isFinished, hasSnapshots, hasInput,
  generateLabel = 'Generate', runLabel = 'Run',
}) {
  return (
    <div className="ctrl-row">
      {onGenerate && (
        <button
          className="ctrl-btn"
          onClick={onGenerate}
          disabled={isLoading || isPlaying}
        >
          {generateLabel}
        </button>
      )}
      {onRun && (
        <button
          className="ctrl-btn primary"
          onClick={onRun}
          disabled={isLoading || isPlaying || !hasInput}
        >
          {isLoading ? 'Loading…' : runLabel}
        </button>
      )}
      {!isPlaying ? (
        <button
          className="ctrl-btn primary"
          onClick={onPlay}
          disabled={isLoading || isFinished}
        >
          ▶ Play
        </button>
      ) : (
        <button className="ctrl-btn" onClick={onPause}>
          ⏸ Pause
        </button>
      )}
      <button
        className="ctrl-btn"
        onClick={onStep}
        disabled={isLoading || isPlaying || isFinished || !hasSnapshots}
      >
        ⏭ Step
      </button>
      <button
        className="ctrl-btn"
        onClick={onReset}
        disabled={!hasSnapshots}
      >
        ↺ Reset
      </button>
    </div>
  );
}
