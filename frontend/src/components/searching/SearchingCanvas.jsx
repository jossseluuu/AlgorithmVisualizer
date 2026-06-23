import { useEffect, useRef } from 'react';

const COLORS = {
  default:   { fill: '#E8F4FF', border: '#5BA4E8' },
  current:   { fill: '#FFF3CD', border: '#D4A820' },
  found:     { fill: '#E4F5EC', border: '#3DAB6A' },
  range:     { fill: '#F0E8FF', border: '#9060D0' },
  mid:       { fill: '#FFE4E4', border: '#D45050' },
  excluded:  { fill: '#F5F5F0', border: '#C8C8C0' },
};

export default function SearchingCanvas({ array, snapshot }) {
  const canvasRef = useRef(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas || !array.length) return;

    const ctx     = canvas.getContext('2d');
    const W       = canvas.width;
    const H       = canvas.height;
    const display = snapshot?.array ?? array;
    const n       = display.length;
    const maxVal  = Math.max(...display, 1);

    const barW    = Math.floor(W / n);
    const barArea = H - 60; // leave room for labels

    const foundAt  = snapshot?.found_at  ?? -1;
    const current  = snapshot?.current   ?? -1;
    const mid      = snapshot?.mid       ?? -1;
    const low      = snapshot?.low       ?? -1;
    const high     = snapshot?.high      ?? -1;

    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = '#FFFFFF';
    ctx.fillRect(0, 0, W, H);

    display.forEach((val, i) => {
      const barH = Math.max(2, Math.floor((val / maxVal) * barArea));
      const x    = i * barW + 1;
      const y    = barArea - barH + 10;
      const w    = barW - 2;

      let scheme;
      if (foundAt === i)                        scheme = COLORS.found;
      else if (mid === i)                       scheme = COLORS.mid;
      else if (current === i)                   scheme = COLORS.current;
      else if (low >= 0 && high >= 0 && i >= low && i <= high) scheme = COLORS.range;
      else if (low >= 0 && high >= 0)           scheme = COLORS.excluded;
      else                                      scheme = COLORS.default;

      ctx.fillStyle   = scheme.fill;
      ctx.strokeStyle = scheme.border;
      ctx.lineWidth   = 1;
      ctx.fillRect(x, y, w, barH);
      ctx.strokeRect(x + 0.5, y + 0.5, w - 1, barH - 1);

      // Index label
      if (n <= 40) {
        ctx.fillStyle = '#666';
        ctx.font = '10px JetBrains Mono, monospace';
        ctx.textAlign = 'center';
        ctx.fillText(String(i), x + w / 2, barArea + 24);
        ctx.fillText(String(val), x + w / 2, barArea + 36);
      }
    });

    // Target indicator
    if (snapshot?.target !== undefined) {
      ctx.fillStyle = '#2C2C2A';
      ctx.font = 'bold 13px JetBrains Mono, monospace';
      ctx.textAlign = 'left';
      ctx.fillText(`Target: ${snapshot.target}`, 8, H - 6);
    }
  }, [array, snapshot]);

  return (
    <canvas
      ref={canvasRef}
      width={900}
      height={500}
      style={{ width: '100%', height: '100%', display: 'block' }}
      aria-label="Searching algorithm visualization"
    />
  );
}
