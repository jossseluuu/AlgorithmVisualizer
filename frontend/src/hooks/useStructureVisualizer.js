import { useState, useRef, useCallback, useEffect } from 'react';
import client from '../api/client';

export function useStructureVisualizer() {
  const [snapshots, setSnapshots]   = useState([]);
  const [currentIdx, setCurrentIdx] = useState(0);
  const [isPlaying, setIsPlaying]   = useState(false);
  const [isLoading, setIsLoading]   = useState(false);
  const [speed, setSpeed]           = useState(600);
  const [structure, setStructure]   = useState('bst');
  const [operation, setOperation]   = useState('insert');
  const [inputValue, setInputValue] = useState('');
  const [metadata, setMetadata]     = useState(null);
  const [error, setError]           = useState(null);

  // Persistent state for each structure
  const [treeValues, setTreeValues]   = useState([]);
  const [heapValues, setHeapValues]   = useState([]);
  const [heapType, setHeapType]       = useState('min');
  const [stackValues, setStackValues] = useState([]);
  const [queueValues, setQueueValues] = useState([]);
  const [trieWords, setTrieWords]     = useState([]);

  const intervalRef = useRef(null);

  const run = useCallback(async () => {
    setIsLoading(true);
    setError(null);
    try {
      const body = { structure, operation };

      if (structure === 'bst') {
        body.value = parseInt(inputValue) || 0;
        body.tree = treeValues;
      } else if (structure === 'heap') {
        body.value = parseInt(inputValue) || 0;
        body.heap = heapValues;
        body.heap_type = heapType;
      } else if (structure === 'trie') {
        body.word = inputValue;
        body.trie_words = trieWords;
      } else if (structure === 'stack') {
        body.value = parseInt(inputValue) || 0;
        body.stack = stackValues;
      } else if (structure === 'queue') {
        body.value = parseInt(inputValue) || 0;
        body.queue = queueValues;
      }

      const { data } = await client.post('/api/structures/run', body);
      setSnapshots(data.snapshots);
      setMetadata(data.metadata);
      setCurrentIdx(0);

      // Update persistent state after successful operation
      if (structure === 'bst' && (operation === 'insert' || operation === 'delete')) {
        const val = parseInt(inputValue) || 0;
        if (operation === 'insert' && !treeValues.includes(val)) {
          setTreeValues(prev => [...prev, val]);
        } else if (operation === 'delete') {
          setTreeValues(prev => prev.filter(v => v !== val));
        }
      } else if (structure === 'heap') {
        const val = parseInt(inputValue) || 0;
        if (operation === 'insert') {
          setHeapValues(prev => [...prev, val]);
        } else if (operation === 'extract' && heapValues.length > 0) {
          // Mirror what the server does: remove root (index 0), keep the rest
          // The server rebuilds the heap internally; we track the logical array
          setHeapValues(prev => prev.slice(0, -1));
        } else if (operation === 'heapify') {
          // heapify reorders the existing values; values stay the same
        }
      } else if (structure === 'trie' && operation === 'insert') {
        if (!trieWords.includes(inputValue)) {
          setTrieWords(prev => [...prev, inputValue]);
        }
      } else if (structure === 'stack') {
        const val = parseInt(inputValue) || 0;
        if (operation === 'push') setStackValues(prev => [...prev, val]);
        else if (operation === 'pop') setStackValues(prev => prev.slice(0, -1));
      } else if (structure === 'queue') {
        const val = parseInt(inputValue) || 0;
        if (operation === 'enqueue') setQueueValues(prev => [...prev, val]);
        else if (operation === 'dequeue') setQueueValues(prev => prev.slice(1));
      }

      return data.snapshots;
    } catch (e) {
      setError(e.message);
    } finally {
      setIsLoading(false);
    }
  }, [structure, operation, inputValue, treeValues, heapValues, heapType, stackValues, queueValues, trieWords]);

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

  const clearStructure = useCallback(() => {
    setSnapshots([]);
    setCurrentIdx(0);
    setIsPlaying(false);
    setTreeValues([]);
    setHeapValues([]);
    setStackValues([]);
    setQueueValues([]);
    setTrieWords([]);
    setMetadata(null);
    setError(null);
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

  // Reset snapshots and persistent state when structure changes
  useEffect(() => {
    setSnapshots([]);
    setCurrentIdx(0);
    setIsPlaying(false);
    setMetadata(null);
    setError(null);
    clearInterval(intervalRef.current);
  }, [structure]);

  const currentSnapshot = snapshots[currentIdx] ?? null;
  const isFinished = currentIdx >= snapshots.length - 1 && snapshots.length > 0;
  const progress = snapshots.length ? (currentIdx / (snapshots.length - 1)) * 100 : 0;

  return {
    snapshots, currentSnapshot, currentIdx, isPlaying, isLoading,
    isFinished, speed, structure, operation, inputValue,
    metadata, error, progress, heapType,
    treeValues, heapValues, stackValues, queueValues, trieWords,
    setSpeed, setStructure, setOperation, setInputValue, setHeapType,
    run, step, play, pause, reset, clearStructure,
  };
}
