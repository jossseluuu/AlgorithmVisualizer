import { useState, useRef, useCallback, useEffect } from 'react';
import client from '../api/client';

const ROWS = 20;
const COLS = 40;

function makeEmptyGrid() {
  return Array.from({ length: ROWS }, () => Array(COLS).fill(0));
}

export function usePathfindingVisualizer() {
  const [grid, setGrid]             = useState(makeEmptyGrid);
  const [start, setStart]           = useState([2, 2]);
  const [end, setEnd]               = useState([ROWS - 3, COLS - 3]);
  const [snapshots, setSnapshots]   = useState([]);
  const [currentIdx, setCurrentIdx] = useState(0);
  const [isPlaying, setIsPlaying]   = useState(false);
  const [isLoading, setIsLoading]   = useState(false);
  const [speed, setSpeed]           = useState(40);
  const [algorithm, setAlgorithm]   = useState('bfs');
  const [metadata, setMetadata]     = useState(null);
  const [drawMode, setDrawMode]     = useState('wall');
  const [error, setError]           = useState(null);

  const intervalRef = useRef(null);

  const resetGrid = useCallback(() => {
    setGrid(makeEmptyGrid());
    setSnapshots([]);
    setCurrentIdx(0);
    setIsPlaying(false);
    setMetadata(null);
    setError(null);
    clearInterval(intervalRef.current);
  }, []);

  const toggleCell = useCallback((r, c) => {
    if (drawMode === 'start') {
      if (r === end[0] && c === end[1]) return;
      setStart([r, c]);
      setGrid(g => {
        const next = g.map(row => [...row]);
        next[r][c] = 0; // clear any wall at the new start
        return next;
      });
      return;
    }
    if (drawMode === 'end') {
      if (r === start[0] && c === start[1]) return;
      setEnd([r, c]);
      setGrid(g => {
        const next = g.map(row => [...row]);
        next[r][c] = 0; // clear any wall at the new end
        return next;
      });
      return;
    }
    // wall mode
    if ((r === start[0] && c === start[1]) || (r === end[0] && c === end[1])) return;
    setGrid(g => {
      const next = g.map(row => [...row]);
      next[r][c] = next[r][c] === 0 ? 1 : 0;
      return next;
    });
  }, [drawMode, start, end]);

  const run = useCallback(async () => {
    setIsLoading(true);
    setError(null);
    try {
      const { data } = await client.post('/api/pathfinding/run', {
        algorithm, grid, start, end,
      });
      setSnapshots(data.snapshots);
      setMetadata(data.metadata);
      setCurrentIdx(0);
      return data.snapshots;
    } catch (e) {
      setError(e.message);
    } finally {
      setIsLoading(false);
    }
  }, [algorithm, grid, start, end]);

  const step = useCallback(() => {
    setCurrentIdx(i => Math.min(i + 1, snapshots.length - 1));
  }, [snapshots.length]);

  const play = useCallback(async () => {
    if (!snapshots.length) {
      const snaps = await run();
      if (snaps?.length) setIsPlaying(true);
      return;
    }
    setIsPlaying(true);
  }, [snapshots.length, run]);

  const pause = useCallback(() => {
    setIsPlaying(false);
    clearInterval(intervalRef.current);
  }, []);

  const reset = useCallback(() => {
    setCurrentIdx(0);
    setIsPlaying(false);
    clearInterval(intervalRef.current);
  }, []);

  useEffect(() => {
    if (!isPlaying || !snapshots.length) return;
    intervalRef.current = setInterval(() => {
      setCurrentIdx(i => {
        if (i >= snapshots.length - 1) {
          setIsPlaying(false);
          clearInterval(intervalRef.current);
          return i;
        }
        return i + 1;
      });
    }, speed);
    return () => clearInterval(intervalRef.current);
  }, [isPlaying, snapshots.length, speed]);

  const currentSnapshot = snapshots[currentIdx] ?? null;
  const isFinished = currentIdx >= snapshots.length - 1 && snapshots.length > 0;
  const progress = snapshots.length ? (currentIdx / (snapshots.length - 1)) * 100 : 0;

  return {
    grid, start, end, rows: ROWS, cols: COLS,
    snapshots, currentSnapshot, currentIdx, isPlaying, isLoading,
    isFinished, speed, algorithm, metadata, drawMode, error, progress,
    setSpeed, setAlgorithm, setStart, setEnd, setDrawMode,
    resetGrid, toggleCell, run, step, play, pause, reset,
  };
}
