import { useState } from 'react';
import Header from './components/layout/Header';
import SortingPage from './pages/SortingPage';
import SearchingPage from './pages/SearchingPage';
import PathfindingPage from './pages/PathfindingPage';
import StructuresPage from './pages/StructuresPage';

export default function App() {
  const [activeTab, setActiveTab] = useState('sorting');

  return (
    <div className="app-shell">
      <Header activeTab={activeTab} onTabChange={setActiveTab} />
      {activeTab === 'sorting'     && <SortingPage />}
      {activeTab === 'searching'   && <SearchingPage />}
      {activeTab === 'pathfinding' && <PathfindingPage />}
      {activeTab === 'structures'  && <StructuresPage />}
    </div>
  );
}
