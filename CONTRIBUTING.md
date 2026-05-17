# Contributing to AlgoVisualizer

Thank you for your interest in contributing.
This guide explains how to add a new algorithm or data structure without breaking the existing architecture.

---

## Development setup

```bash
# Backend (terminal 1)
cd backend
python -m venv venv && venv\Scripts\activate   # Windows
pip install -r requirements.txt
python app.py

# Frontend (terminal 2)
cd frontend
npm install
npm run dev
```

---

## Adding a new sorting algorithm

### 1. Create the algorithm file

`backend/algorithms/sorting/your_algorithm.py`

Every sorting algorithm follows the same snapshot contract:

```python
from typing import List, Dict, Any

def your_algorithm(array: List[int]) -> List[Dict[str, Any]]:
    snapshots = []
    arr = array.copy()
    sorted_indices = set()
    stats = {"comparisons": 0, "swaps": 0}

    def _snapshot(comparing=[], swapping=[], pivot=[], step=""):
        snapshots.append({
            "array":       arr.copy(),
            "comparing":   list(comparing),
            "swapping":    list(swapping),
            "sorted":      list(sorted_indices),
            "pivot":       list(pivot),
            "step":        step,
            "comparisons": stats["comparisons"],
            "swaps":       stats["swaps"],
        })

    # --- your algorithm logic here ---
    # call _snapshot() at every significant operation

    _snapshot(step="Array is sorted!")
    return snapshots
```

**Rules:**
- `comparing` — indices being read/compared (shown in amber)
- `swapping` — indices being written/moved (shown in red)
- `sorted` — indices in their final position (shown in green)
- `pivot` — pivot index for Quick Sort variants (shown in purple)
- Emit at least one snapshot per comparison and per swap
- The last snapshot must have the array in sorted order

### 2. Register the algorithm in the route

`backend/routes/sorting.py`:

```python
from algorithms.sorting.your_algorithm import your_algorithm

ALGORITHMS = {
    # ... existing entries ...
    "your_algorithm": (your_algorithm, "O(?)", "O(?)", True, "Your Algorithm Name"),
}
```

The tuple is `(function, time_complexity, space_complexity, stable, display_name)`.

### 3. Add it to the frontend selector

`frontend/src/pages/SortingPage.jsx`:

```jsx
const ALGORITHMS = [
  // ... existing entries ...
  { id: 'your_algorithm', name: 'Your Algorithm', time: 'O(?)' },
];
```

### 4. Verify

```bash
curl -X POST http://localhost:5000/api/sorting/run \
  -H "Content-Type: application/json" \
  -d '{"algorithm":"your_algorithm","array":[5,3,8,1,9,2]}'
```

The last snapshot's `array` field must equal `[1,3,5,6,8,9]`.

---

## Adding a new pathfinding algorithm

### 1. Create the algorithm file

`backend/algorithms/pathfinding/your_algorithm.py`

```python
from typing import List, Dict, Any, Tuple

def your_algorithm(
    grid: List[List[int]],
    start: Tuple[int, int],
    end: Tuple[int, int]
) -> List[Dict[str, Any]]:
    snapshots = []
    # ...

    def _snapshot(current=None, found=False, path=[], step="",
                  visited_list=[], frontier_list=[]):
        snapshots.append({
            "visited":  list(visited_list),
            "frontier": list(frontier_list),
            "path":     list(path),
            "current":  f"{current[0]},{current[1]}" if current else "",
            "found":    found,
            "step":     step,
        })

    # Cell keys are "row,col" strings, e.g. "2,3"
    # grid[r][c] == 0 → passable, == 1 → wall

    return snapshots
```

### 2. Register in the route

`backend/routes/pathfinding.py`:

```python
from algorithms.pathfinding.your_algorithm import your_algorithm

ALGORITHMS = {
    # ...
    "your_algorithm": (your_algorithm, "O(?)", "O(?)", True, False, "Your Algorithm"),
}
```

Tuple: `(function, time_complexity, space_complexity, optimal, weighted, display_name)`.

### 3. Add to frontend

`frontend/src/pages/PathfindingPage.jsx`:

```jsx
const ALGORITHMS = [
  // ...
  { id: 'your_algorithm', name: 'Your Algorithm', time: 'O(?)' },
];
```

---

## Adding a new data structure

### 1. Create the data structure file

`backend/algorithms/data_structures/your_structure.py`

Each snapshot must include:
- `nodes` — list of `{ id, value, x, y, state }` objects
- `edges` — list of `{ from, to }` objects (use node `id` values)
- `step` — human-readable description
- `highlight_path` — list of node ids to highlight the active traversal path

Node states: `"default"`, `"active"`, `"found"`, `"deleted"`.

The backend is responsible for computing `x, y` coordinates. Use the in-order traversal counter pattern from [bst.py](backend/algorithms/data_structures/bst.py) as reference.

### 2. Create a React renderer

`frontend/src/components/structures/YourRenderer.jsx`

The renderer receives `snapshot` (one snapshot object) and renders it as an SVG. Use [BSTRenderer.jsx](frontend/src/components/structures/BSTRenderer.jsx) as reference.

### 3. Wire up the router

`frontend/src/components/structures/StructureCanvas.jsx`:

```jsx
import YourRenderer from './YourRenderer';

export default function StructureCanvas({ structure, snapshot }) {
  // ...
  if (structure === 'your_structure') return <YourRenderer snapshot={snapshot} />;
}
```

### 4. Register in the route

`backend/routes/structures.py` — add a new `elif structure == "your_structure":` block.

### 5. Add to the frontend page

`frontend/src/pages/StructuresPage.jsx` — add an entry to the `STRUCTURES` array.

---

## Code style

- **Python:** PEP 8, type hints on public functions, no external algorithm libraries
- **JavaScript:** Functional React (hooks only), no class components, no external animation libraries
- **CSS:** Custom properties only — no new utility classes, no Tailwind
- **Colors:** Only from the Paper & Ink palette defined in `global.css`
- **No `console.log`** in committed code

## Pull request checklist

- [ ] Algorithm produces correct output on at least 3 test cases
- [ ] Snapshot contract matches the format described above
- [ ] Frontend selector updated
- [ ] No new dependencies added to `requirements.txt` or `package.json` without discussion
- [ ] `npm run build` passes with no errors
- [ ] `python app.py` starts without errors
