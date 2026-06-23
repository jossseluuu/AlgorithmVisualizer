from flask import Blueprint, request, jsonify
from algorithms.pathfinding.bfs import bfs
from algorithms.pathfinding.dfs import dfs
from algorithms.pathfinding.dijkstra import dijkstra
from algorithms.pathfinding.a_star import a_star

pathfinding_bp = Blueprint("pathfinding", __name__)

ALGORITHMS = {
    "bfs":      (bfs,      "O(V+E)",         "O(V)", True,  False, "BFS"),
    "dfs":      (dfs,      "O(V+E)",         "O(V)", False, False, "DFS"),
    "dijkstra": (dijkstra, "O((V+E) log V)", "O(V)", True,  True,  "Dijkstra"),
    "a_star":   (a_star,   "O((V+E) log V)", "O(V)", True,  True,  "A* (Manhattan)"),
}

MAX_GRID_ROWS = 50
MAX_GRID_COLS = 100


@pathfinding_bp.route("/api/pathfinding/run", methods=["POST"])
def run_pathfinding():
    body = request.get_json(silent=True) or {}
    algorithm = body.get("algorithm", "bfs")
    grid  = body.get("grid", [])
    start = body.get("start", [0, 0])
    end   = body.get("end", [0, 0])

    if algorithm not in ALGORITHMS:
        return jsonify({"ok": False, "error": f"Unknown algorithm: {algorithm}"}), 400
    if not isinstance(grid, list) or not grid:
        return jsonify({"ok": False, "error": "Field 'grid' must be a non-empty 2D list"}), 400
    if not isinstance(start, list) or len(start) != 2:
        return jsonify({"ok": False, "error": "Field 'start' must be [row, col]"}), 400
    if not isinstance(end, list) or len(end) != 2:
        return jsonify({"ok": False, "error": "Field 'end' must be [row, col]"}), 400

    rows = len(grid)
    cols = len(grid[0]) if grid else 0
    if rows > MAX_GRID_ROWS or cols > MAX_GRID_COLS:
        return jsonify({"ok": False, "error": f"Grid too large (max {MAX_GRID_ROWS}×{MAX_GRID_COLS})"}), 400

    sr, sc = int(start[0]), int(start[1])
    er, ec = int(end[0]),   int(end[1])
    if not (0 <= sr < rows and 0 <= sc < cols):
        return jsonify({"ok": False, "error": "Start cell is out of bounds"}), 400
    if not (0 <= er < rows and 0 <= ec < cols):
        return jsonify({"ok": False, "error": "End cell is out of bounds"}), 400
    if grid[sr][sc] == 1:
        return jsonify({"ok": False, "error": "Start cell is a wall"}), 400
    if grid[er][ec] == 1:
        return jsonify({"ok": False, "error": "End cell is a wall"}), 400

    fn, time_c, space_c, optimal, weighted, name = ALGORITHMS[algorithm]
    snapshots = fn(grid, (sr, sc), (er, ec))
    last = snapshots[-1] if snapshots else {}

    return jsonify({
        "ok": True,
        "snapshots": snapshots,
        "metadata": {
            "algorithm":        algorithm,
            "name":             name,
            "grid_rows":        rows,
            "grid_cols":        cols,
            "total_steps":      len(snapshots),
            "path_found":       last.get("found", False),
            "path_length":      len(last.get("path", [])),
            "time_complexity":  time_c,
            "space_complexity": space_c,
            "optimal":          optimal,
            "weighted":         weighted,
        },
        "error": None,
    })
