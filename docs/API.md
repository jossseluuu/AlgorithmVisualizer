# API Reference

Base URL (development): `http://localhost:5000`

All endpoints return JSON. On error, `ok` is `false` and `error` contains a human-readable message.

---

## GET /api/health

Health check.

**Response**
```json
{ "ok": true, "status": "running" }
```

---

## GET /api/algorithms

Returns the full catalog of available algorithms and structures with their metadata.

**Response**
```json
{
  "ok": true,
  "algorithms": {
    "sorting": [
      {
        "id":     "bubble_sort",
        "name":   "Bubble Sort",
        "time":   "O(n²)",
        "space":  "O(1)",
        "stable": true
      }
    ],
    "pathfinding": [
      {
        "id":       "bfs",
        "name":     "BFS",
        "optimal":  true,
        "weighted": false
      }
    ],
    "structures": [
      {
        "id":         "bst",
        "name":       "Binary Search Tree",
        "operations": ["insert", "search", "delete", "inorder"]
      }
    ]
  }
}
```

---

## POST /api/sorting/run

Executes a sorting algorithm on the provided array and returns all intermediate snapshots.

**Request body**
```json
{
  "algorithm": "merge_sort",
  "array":     [42, 17, 85, 33, 61, 9]
}
```

| Field | Type | Required | Values |
|-------|------|----------|--------|
| `algorithm` | string | yes | `bubble_sort` `selection_sort` `insertion_sort` `merge_sort` `quick_sort` `heap_sort` `shell_sort` |
| `array` | number[] | yes | Array of integers to sort |

**Response**
```json
{
  "ok": true,
  "snapshots": [
    {
      "array":       [42, 17, 85, 33, 61, 9],
      "comparing":   [0, 1],
      "swapping":    [],
      "sorted":      [],
      "pivot":       [],
      "step":        "Comparing 42 and 17",
      "comparisons": 1,
      "swaps":       0
    }
  ],
  "metadata": {
    "algorithm":        "merge_sort",
    "name":             "Merge Sort",
    "input_size":       6,
    "total_steps":      42,
    "comparisons":      14,
    "swaps":            9,
    "time_complexity":  "O(n log n)",
    "space_complexity": "O(n)",
    "stable":           true
  },
  "error": null
}
```

### Snapshot fields

| Field | Type | Description |
|-------|------|-------------|
| `array` | number[] | Current state of the array at this step |
| `comparing` | number[] | Indices of elements being compared (0–2 items) |
| `swapping` | number[] | Indices of elements being swapped/moved |
| `sorted` | number[] | Indices that are in their final sorted position |
| `pivot` | number[] | Index of the pivot element (Quick Sort only) |
| `step` | string | Human-readable description of this operation |
| `comparisons` | number | Cumulative comparison count up to this step |
| `swaps` | number | Cumulative swap/move count up to this step |

---

## POST /api/pathfinding/run

Executes a pathfinding algorithm on a 2D grid and returns all intermediate snapshots.

**Request body**
```json
{
  "algorithm": "a_star",
  "grid":      [[0,0,0,1,0],[0,1,0,0,0],[0,0,0,1,0]],
  "start":     [0, 0],
  "end":       [2, 4]
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `algorithm` | string | yes | `bfs` `dfs` `dijkstra` `a_star` |
| `grid` | number[][] | yes | 2D array — `0` = passable, `1` = wall |
| `start` | [row, col] | yes | Start cell coordinates |
| `end` | [row, col] | yes | End cell coordinates |

**Response**
```json
{
  "ok": true,
  "snapshots": [
    {
      "visited":  ["0,0", "0,1"],
      "frontier": ["0,2", "1,0"],
      "path":     [],
      "current":  "0,1",
      "found":    false,
      "step":     "Visiting (0,1) — queue: 2 nodes"
    }
  ],
  "metadata": {
    "algorithm":        "a_star",
    "name":             "A* (Manhattan)",
    "grid_rows":        3,
    "grid_cols":        5,
    "total_steps":      18,
    "path_found":       true,
    "path_length":      7,
    "time_complexity":  "O((V+E) log V)",
    "space_complexity": "O(V)",
    "optimal":          true,
    "weighted":         true
  },
  "error": null
}
```

### Snapshot fields

| Field | Type | Description |
|-------|------|-------------|
| `visited` | string[] | Cells fully processed, as `"row,col"` strings |
| `frontier` | string[] | Cells in the open/pending set |
| `path` | string[] | Final path cells (only populated in the last snapshot when `found=true`) |
| `current` | string | Cell being processed at this step |
| `found` | boolean | Whether the end cell has been reached |
| `step` | string | Human-readable description |

---

## POST /api/structures/run

Performs a single operation on a data structure and returns all intermediate snapshots.

**Request body — BST**
```json
{
  "structure": "bst",
  "operation": "insert",
  "value":     42,
  "tree":      [20, 10, 30]
}
```

**Request body — Heap**
```json
{
  "structure": "heap",
  "operation": "insert",
  "value":     15,
  "heap":      [5, 10, 8],
  "heap_type": "min"
}
```

**Request body — Trie**
```json
{
  "structure":  "trie",
  "operation":  "insert",
  "word":       "hello",
  "trie_words": ["hi", "hey"]
}
```

**Request body — Stack / Queue**
```json
{
  "structure": "stack",
  "operation": "push",
  "value":     7,
  "stack":     [1, 3, 5]
}
```

### Operations per structure

| Structure | Operations | Needs `value` | Needs `word` |
|-----------|-----------|---------------|--------------|
| `bst` | `insert` `search` `delete` `inorder` | Yes | No |
| `heap` | `insert` `extract` `heapify` | Yes (except `extract`) | No |
| `trie` | `insert` `search` `delete` `autocomplete` | No | Yes |
| `stack` | `push` `pop` `peek` | Yes (push) | No |
| `queue` | `enqueue` `dequeue` `peek` | Yes (enqueue) | No |

**Response**
```json
{
  "ok": true,
  "snapshots": [
    {
      "nodes": [
        { "id": 139921, "value": 50, "x": 140, "y": 60, "state": "default" },
        { "id": 139922, "value": 30, "x": 60,  "y": 150, "state": "active" }
      ],
      "edges": [
        { "from": 139921, "to": 139922 }
      ],
      "step":           "Comparing 42 < 50, going left",
      "highlight_path": [139921, 139922]
    }
  ],
  "metadata": {
    "structure":        "bst",
    "operation":        "insert",
    "time_complexity":  "O(log n) avg",
    "space_complexity": "O(n)",
    "total_steps":      4
  },
  "error": null
}
```

### Node states

| State | Color | Meaning |
|-------|-------|---------|
| `default` | Blue pastel | Node at rest |
| `active` | Amber pastel | Currently being visited/compared |
| `found` | Green pastel | Target found |
| `deleted` | Red pastel | Node being removed |

### Node coordinate system

BST and Heap nodes include pre-computed `x` and `y` coordinates (in pixels) calculated by the backend using an in-order traversal layout algorithm. The frontend renders them directly without any layout calculation.

---

## Error responses

```json
{
  "ok":    false,
  "error": "Unknown algorithm: bogosort"
}
```

HTTP status codes used:
- `200` — success
- `400` — bad request (unknown algorithm, missing array, etc.)
- `500` — internal server error

---

## cURL examples

```bash
# Health check
curl http://localhost:5000/api/health

# Bubble sort a small array
curl -X POST http://localhost:5000/api/sorting/run \
  -H "Content-Type: application/json" \
  -d '{"algorithm":"bubble_sort","array":[5,3,8,1,9,2]}'

# BFS on a 5x5 open grid
curl -X POST http://localhost:5000/api/pathfinding/run \
  -H "Content-Type: application/json" \
  -d '{
    "algorithm": "bfs",
    "grid": [[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]],
    "start": [0,0],
    "end": [4,4]
  }'

# Insert 50 into an empty BST
curl -X POST http://localhost:5000/api/structures/run \
  -H "Content-Type: application/json" \
  -d '{"structure":"bst","operation":"insert","value":50,"tree":[]}'

# Insert 'hello' into a trie that already has 'hi'
curl -X POST http://localhost:5000/api/structures/run \
  -H "Content-Type: application/json" \
  -d '{"structure":"trie","operation":"insert","word":"hello","trie_words":["hi"]}'
```
