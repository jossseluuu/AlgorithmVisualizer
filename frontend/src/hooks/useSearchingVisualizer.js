import { useState, useRef, useCallback, useEffect } from 'react';
import client from '../api/client';

export function useSearchingVisualizer() {
  const [snapshots, setSnapshots]   = useState([]);
  const [currentIdx, setCurrentIdx] = useState(0);
  const [isPlaying, setIsPlaying]   = useState(false);
  const [isLoading, setIsLoading]   = useState(false);
  const [speed, setSpeed]           = useState(200);
  const [arraySize, setArraySize]   = useState(20);
  const [algorithm, setAlgorithm]   = useState('linear_search');
  const [metadata, setMetadata]     = useState(null);
  const [array, setArray]           = useState([]);
  const [target, setTarget]         = useState('');
  const [error, setError]           = useState(null);

  const intervalRef = useRef(null);

  const generateArray = useCallback(() => {
    const arr = Array.from({ length: arraySize }, () => Math.floor(Math.random() * 90) + 10);
    setArray(arr);
    setSnapshots([]);
    setCurrentIdx(0);
    setIsPlaying(false);
    setMetadata(null);
    setError(null);
    clearInterval(intervalRef.current);
  }, [arraySize]);

  const run = useCallback(async (arr = array) => {
    if (!arr.length) return;
    const t = parseInt(target);
    if (isNaN(t)) {
      setError('Please enter a valid target number.');
      return;
    }
    setIsLoading(true);
    setError(null);
    try {
      const { data } = await client.post('/api/searching/run', { algorithm, array: arr, target: t });
      setSnapshots(data.snapshots);
      setMetadata(data.metadata);
      setCurrentIdx(0);
      return data.snapshots;
    } catch (e) {
      setError(e.message);
    } finally {
      setIsLoading(false);
    }
  }, [algorithm, array, target]);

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

  useEffect(() => { generateArray(); }, [arraySize]);

  const currentSnapshot = snapshots[currentIdx] ?? null;
  const isFinished = currentIdx >= snapshots.length - 1 && snapshots.length > 0;
  const progress = snapshots.length ? (currentIdx / (snapshots.length - 1)) * 100 : 0;

  return {
    array, snapshots, currentSnapshot, currentIdx, isPlaying, isLoading,
    isFinished, speed, arraySize, algorithm, metadata, error, progress, target,
    setSpeed, setArraySize, setAlgorithm, setTarget,
    generateArray, run, step, play, pause, reset,
  };
}
