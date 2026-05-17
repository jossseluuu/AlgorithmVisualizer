# AlgoVisualizer

An interactive, real-time algorithm visualization tool built as a fullstack portfolio project.
Visualizes sorting algorithms, pathfinding algorithms, and classic data structures
through an educational, step-by-step canvas interface.

> **Design philosophy:** Paper & Ink — a warm paper notebook aesthetic.
> Color only appears where it matters: on the canvas, during execution.

---

## Features

### Sorting — Canvas bar visualization
| Algorithm | Time | Space | Stable |
|-----------|------|-------|--------|
| Bubble Sort | O(n²) | O(1) | Yes |
| Selection Sort | O(n²) | O(1) | No |
| Insertion Sort | O(n²) | O(1) | Yes |
| Merge Sort | O(n log n) | O(n) | Yes |
| Quick Sort | O(n log n) avg | O(log n) | No |
| Heap Sort | O(n log n) | O(1) | No |
| Shell Sort | O(n log² n) | O(1) | No |

### Pathfinding — Interactive 2D grid
| Algorithm | Optimal | Weighted |
|-----------|---------|----------|
| BFS | Yes (unweighted) | No |
| DFS | No | No |
| Dijkstra | Yes | Yes |
| A* (Manhattan) | Yes | Yes |

### Data Structures — SVG node/edge renderer
| Structure | Operations |
|-----------|-----------|
| Binary Search Tree | Insert · Search · Delete · In-order traversal |
| Min / Max Heap | Insert · Extract · Heapify |
| Trie | Insert · Search · Delete · Autocomplete |
| Stack | Push · Pop · Peek |
| Queue | Enqueue · Dequeue · Peek |

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│  React 18 + Vite  (port 3000)                               │
│                                                             │
│  POST /api/sorting/run ──────────────────────────────────┐  │
│  POST /api/pathfinding/run                               │  │
│  POST /api/structures/run                                │  │
└──────────────────────────────────────────────────────────┼──┘
                                                           │
                              Proxy (vite.config.js)       │
                                                           ▼
                          ┌────────────────────────────────────┐
                          │  Python 3.11 + Flask  (port 5000)  │
                          │                                    │
                          │  Stateless — each request runs     │
                          │  the full algorithm and returns    │
                          │  all snapshots in one response     │
                          └────────────────────────────────────┘
```

**Key design decision:** The backend executes the algorithm once and returns the complete list of snapshots. The frontend stores them locally and replays with `setInterval` — this decouples animation speed from network latency and allows frame-perfect step-by-step control without any websocket or streaming complexity.

---

## Tech Stack

| Layer | Tech |
|-------|------|
| Frontend | React 18, Vite 5, Canvas API, SVG, Axios |
| Styling | Pure CSS custom properties — no Tailwind, no CSS-in-JS |
| Typography | JetBrains Mono (Google Fonts) |
| Backend | Python 3.11, Flask 3, Flask-CORS |
| Deployment | Vercel (frontend) · Railway (backend) |

---

## Project Structure

```
AlgoVisualizer/
├── backend/
│   ├── app.py                          # Flask app entry point
│   ├── config.py                       # Environment config
│   ├── requirements.txt
│   ├── .env.example
│   ├── algorithms/
│   │   ├── sorting/
│   │   │   ├── bubble_sort.py
│   │   │   ├── selection_sort.py
│   │   │   ├── insertion_sort.py
│   │   │   ├── merge_sort.py
│   │   │   ├── quick_sort.py
│   │   │   ├── heap_sort.py
│   │   │   └── shell_sort.py
│   │   ├── pathfinding/
│   │   │   ├── bfs.py
│   │   │   ├── dfs.py
│   │   │   ├── dijkstra.py
│   │   │   └── a_star.py
│   │   └── data_structures/
│   │       ├── bst.py
│   │       ├── heap.py
│   │       ├── trie.py
│   │       └── stack_queue.py
│   └── routes/
│       ├── sorting.py                  # POST /api/sorting/run
│       ├── pathfinding.py              # POST /api/pathfinding/run
│       ├── structures.py               # POST /api/structures/run
│       └── meta.py                     # GET  /api/algorithms
└── frontend/
    ├── index.html
    ├── vite.config.js
    ├── package.json
    └── src/
        ├── main.jsx
        ├── App.jsx
        ├── styles/
        │   ├── global.css              # CSS variables + reset
        │   ├── layout.css              # Header, canvas area, control panel
        │   └── components.css          # Buttons, sliders, edu panel, legend
        ├── api/
        │   └── client.js               # Axios instance
        ├── hooks/
        │   ├── useSortingVisualizer.js
        │   ├── usePathfindingVisualizer.js
        │   └── useStructureVisualizer.js
        ├── components/
        │   ├── layout/   Header · ControlPanel
        │   ├── ui/       AlgoSelector · SpeedSlider · ControlButtons · EduPanel · ColorLegend
        │   ├── sorting/  SortingCanvas
        │   ├── pathfinding/ PathfindingCanvas
        │   └── structures/  BSTRenderer · HeapRenderer · TrieRenderer · StructureCanvas
        └── pages/
            ├── SortingPage.jsx
            ├── PathfindingPage.jsx
            └── StructuresPage.jsx
```

---

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+
- npm 9+

### 1. Clone the repository

```bash
git clone https://github.com/your-username/AlgoVisualizer.git
cd AlgoVisualizer
```

### 2. Backend setup

```bash
cd backend

# Create and activate a virtual environment (recommended)
python -m venv venv

# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment variables
cp .env.example .env

# Start the server
python app.py
```

The API will be available at `http://localhost:5000`.

### 3. Frontend setup

```bash
cd frontend

# Install dependencies
npm install

# Copy environment variables
cp .env.example .env

# Start the dev server
npm run dev
```

Open `http://localhost:3000` in your browser.

> The Vite dev server proxies all `/api/*` requests to `http://localhost:5000`,
> so no CORS configuration is needed during development.

---

## API Reference

See [docs/API.md](docs/API.md) for the full API reference.

### Quick overview

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| GET | `/api/algorithms` | List all algorithms with metadata |
| POST | `/api/sorting/run` | Run a sorting algorithm |
| POST | `/api/pathfinding/run` | Run a pathfinding algorithm |
| POST | `/api/structures/run` | Operate on a data structure |

---

## Snapshot format

Every algorithm returns a list of **snapshots** — one per significant operation. The frontend replays them at the user-controlled speed.

### Sorting snapshot

```json
{
  "array":       [42, 17, 85, 33],
  "comparing":   [1, 2],
  "swapping":    [],
  "sorted":      [3],
  "pivot":       [],
  "step":        "Comparing 17 and 85",
  "comparisons": 14,
  "swaps":       3
}
```

### Pathfinding snapshot

```json
{
  "visited":  ["0,0", "0,1", "1,0"],
  "frontier": ["0,2", "2,0"],
  "path":     [],
  "current":  "1,0",
  "found":    false,
  "step":     "Visiting (1,0) — queue: 3 nodes"
}
```

### Data structure snapshot (BST)

```json
{
  "nodes": [
    { "id": 1, "value": 50, "x": 400, "y": 60,  "state": "default" },
    { "id": 2, "value": 30, "x": 200, "y": 160, "state": "active"  }
  ],
  "edges": [
    { "from": 1, "to": 2 }
  ],
  "step":           "Comparing 35 < 50, going left",
  "highlight_path": [1, 2]
}
```

---

## Color system

The entire UI uses the **Paper & Ink** palette — warm paper background, ink text, pastel semantic colors.

| State | Fill | Border | Used in |
|-------|------|--------|---------|
| Default | `#E8F4FF` | `#5BA4E8` | Bars, nodes at rest |
| Comparing | `#FFF3CD` | `#D4A820` | Amber — active comparison |
| Swapping | `#FFE4E4` | `#D45050` | Red — elements being moved |
| Sorted | `#E4F5EC` | `#3DAB6A` | Green — final position |
| Pivot | `#F0E8FF` | `#9060D0` | Purple — Quick Sort pivot |
| Visited | `#F0E8FF` | `#C4A0F0` | Pathfinding visited cells |
| Frontier | `#FFF0E4` | `#F5B880` | BFS/Dijkstra open set |
| Path | `#FFF3CD` | `#D4A820` | Final shortest path |

---

## Deployment

### Backend → Railway

1. Create a new project on [Railway](https://railway.app)
2. Connect your GitHub repository
3. Set the root directory to `backend/`
4. Railway auto-detects Python — it will run `python app.py`
5. Set environment variable: `FLASK_ENV=production`
6. Copy the Railway public URL

### Frontend → Vercel

1. Import your repository on [Vercel](https://vercel.com)
2. Set the root directory to `frontend/`
3. Set environment variable: `VITE_API_URL=https://your-railway-url.railway.app`
4. Deploy — Vercel auto-detects Vite

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on adding new algorithms or structures.

---

## License

[MIT](LICENSE) — José Luis López, 2025
