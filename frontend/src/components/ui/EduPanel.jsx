export default function EduPanel({ metadata, snapshot, currentIdx, totalSteps }) {
  if (!metadata) return null;

  const rows = [];

  if (metadata.time_complexity)  rows.push({ label: 'Time',   value: metadata.time_complexity });
  if (metadata.space_complexity) rows.push({ label: 'Space',  value: metadata.space_complexity });
  if (metadata.stable !== undefined) rows.push({ label: 'Stable', value: metadata.stable ? 'Yes' : 'No' });
  if (metadata.optimal !== undefined) rows.push({ label: 'Optimal', value: metadata.optimal ? 'Yes' : 'No' });
  if (metadata.weighted !== undefined) rows.push({ label: 'Weighted', value: metadata.weighted ? 'Yes' : 'No' });
  if (snapshot?.comparisons !== undefined) rows.push({ label: 'Comparisons', value: snapshot.comparisons });
  if (snapshot?.swaps !== undefined) rows.push({ label: 'Swaps', value: snapshot.swaps });
  if (totalSteps) rows.push({ label: 'Step', value: `${currentIdx + 1} / ${totalSteps}` });

  return (
    <div className="edu-panel">
      {rows.map(r => (
        <div key={r.label} className="edu-row">
          <span className="edu-label">{r.label}</span>
          <span className="edu-value">{r.value}</span>
        </div>
      ))}
      {snapshot?.step && (
        <div className="edu-step">{snapshot.step}</div>
      )}
    </div>
  );
}
