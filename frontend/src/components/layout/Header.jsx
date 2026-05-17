export default function Header({ activeTab, onTabChange }) {
  const tabs = [
    { id: 'sorting',     label: 'Sorting' },
    { id: 'pathfinding', label: 'Pathfinding' },
    { id: 'structures',  label: 'Data Structures' },
  ];

  return (
    <header className="header">
      <span className="logo">AlgoVisualizer</span>
      <nav className="tab-group">
        {tabs.map(tab => (
          <button
            key={tab.id}
            className={`tab${activeTab === tab.id ? ' active' : ''}`}
            onClick={() => onTabChange(tab.id)}
          >
            {tab.label}
          </button>
        ))}
      </nav>
    </header>
  );
}
