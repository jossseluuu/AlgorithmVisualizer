import { useRef, useEffect, useCallback } from 'react';

const CELL_COLORS = {
  empty:    { fill: '#FFFFFF', border: '#EFEFEB' },
  wall:     { fill: '#2C2C2A', border: '#1C1C1A' },
  start:    { fill: '#E4F5EC', border: '#3DAB6A' },
  end:      { fill: '#FFE4E4', border: '#D45050' },
  visited:  { fill: '#F0E8FF', border: '#C4A0F0' },
  frontier: { fill: '#FFF0E4', border: '#F5B880' },
  path:     { fill: '#FFF3CD', border: '#D4A820' },
};

export default function PathfindingCanvas({ grid, start, end, snapshot, rows, cols, onCellClick }) {
  const canvasRef = useRef(null);

  const draw = useCallback(() => {
    const canvas = canvasRef.current;
    if (!canvas || !grid.length) return;

    const ctx  = canvas.getContext('2d');
    const W    = canvas.width;
    const H    = canvas.height;
    const cellW = W / cols;
    const cellH = H / rows;

    const visitedSet  = new Set(snapshot?.visited  ?? []);
    const frontierSet = new Set(snapshot?.frontier ?? []);
    const pathSet     = new Set(snapshot?.path     ?? []);
    const current     = snapshot?.current ?? '';

    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = '#FAFAF8';
    ctx.fillRect(0, 0, W, H);

    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const key = `${r},${c}`;
        const x = c * cellW;
        const y = r * cellH;

        let scheme;
        if (r === start[0] && c === start[1])   scheme = CELL_COLORS.start;
        else if (r === end[0] && c === end[1])  scheme = CELL_COLORS.end;
        else if (grid[r][c] === 1)               scheme = CELL_COLORS.wall;
        else if (pathSet.has(key))               scheme = CELL_COLORS.path;
        else if (key === current)                scheme = CELL_COLORS.frontier;
        else if (frontierSet.has(key))           scheme = CELL_COLORS.frontier;
        else if (visitedSet.has(key))            scheme = CELL_COLORS.visited;
        else                                     scheme = CELL_COLORS.empty;

        ctx.fillStyle   = scheme.fill;
        ctx.strokeStyle = scheme.border;
        ctx.lineWidth   = 0.5;
        ctx.fillRect(x, y, cellW, cellH);
        ctx.strokeRect(x + 0.5, y + 0.5, cellW - 1, cellH - 1);
      }
    }
  }, [grid, start, end, snapshot, rows, cols]);

  useEffect(() => { draw(); }, [draw]);

  const handleClick = useCallback((e) => {
    if (!onCellClick) return;
    const canvas = canvasRef.current;
    const rect   = canvas.getBoundingClientRect();
    const scaleX = canvas.width  / rect.width;
    const scaleY = canvas.height / rect.height;
    const x = (e.clientX - rect.left) * scaleX;
    const y = (e.clientY - rect.top)  * scaleY;
    const c = Math.floor(x / (canvas.width  / cols));
    const r = Math.floor(y / (canvas.height / rows));
    if (r >= 0 && r < rows && c >= 0 && c < cols) {
      onCellClick(r, c);
    }
  }, [onCellClick, rows, cols]);

  const handleMouseMove = useCallback((e) => {
    if (e.buttons !== 1) return;
    handleClick(e);
  }, [handleClick]);

  return (
    <canvas
      ref={canvasRef}
      width={900}
      height={450}
      style={{ width: '100%', height: '100%', display: 'block', cursor: 'crosshair' }}
      onClick={handleClick}
      onMouseMove={handleMouseMove}
      aria-label="Pathfinding grid visualization"
    />
  );
}
