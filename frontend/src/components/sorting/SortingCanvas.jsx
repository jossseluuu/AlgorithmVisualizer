import { useEffect, useRef } from 'react';

const COLORS = {
  default:   { fill: '#E8F4FF', border: '#5BA4E8' },
  comparing: { fill: '#FFF3CD', border: '#D4A820' },
  swapping:  { fill: '#FFE4E4', border: '#D45050' },
  sorted:    { fill: '#E4F5EC', border: '#3DAB6A' },
  pivot:     { fill: '#F0E8FF', border: '#9060D0' },
};

export default function SortingCanvas({ array, snapshot }) {
  const canvasRef = useRef(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas || !array.length) return;

    const ctx     = canvas.getContext('2d');
    const W       = canvas.width;
    const H       = canvas.height;
    const display = snapshot?.array ?? array;
    const maxVal  = Math.max(...display);
    const barW    = Math.floor(W / display.length);

    const comparing = new Set(snapshot?.comparing ?? []);
    const swapping  = new Set(snapshot?.swapping  ?? []);
    const sorted    = new Set(snapshot?.sorted    ?? []);
    const pivot     = new Set(snapshot?.pivot     ?? []);

    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = '#FFFFFF';
    ctx.fillRect(0, 0, W, H);

    display.forEach((val, i) => {
      const barH = Math.max(2, Math.floor((val / maxVal) * (H - 20)));
      const x    = i * barW + 1;
      const y    = H - barH;
      const w    = barW - 2;

      let scheme;
      if      (pivot.has(i))     scheme = COLORS.pivot;
      else if (swapping.has(i))  scheme = COLORS.swapping;
      else if (comparing.has(i)) scheme = COLORS.comparing;
      else if (sorted.has(i))    scheme = COLORS.sorted;
      else                       scheme = COLORS.default;

      ctx.fillStyle   = scheme.fill;
      ctx.strokeStyle = scheme.border;
      ctx.lineWidth   = 1;
      ctx.fillRect(x, y, w, barH);
      ctx.strokeRect(x + 0.5, y + 0.5, w - 1, barH - 1);
    });
  }, [array, snapshot]);

  return (
    <canvas
      ref={canvasRef}
      width={900}
      height={500}
      style={{ width: '100%', height: '100%', display: 'block' }}
      aria-label="Sorting algorithm visualization"
    />
  );
}
