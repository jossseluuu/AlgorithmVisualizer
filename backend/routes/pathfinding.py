from flask import Blueprint, request, jsonify
from algorithms.pathfinding.bfs import bfs
from algorithms.pathfinding.dfs import dfs
from algorithms.pathfinding.dijkstra import dijkstra
from algorithms.pathfinding.a_star import a_star

pathfinding_bp = Blueprint("pathfinding", __name__)

ALGORITHMS = {
    "bfs":      (bfs,      "O(V+E)",   "O(V)", True,  False, "BFS"),
    "dfs":      (dfs,      "O(V+E)",   "O(V)", False, False, "DFS"),
    "dijkstra": (dijkstra, "O((V+E) log V)", "O(V)", True, True, "Dijkstra"),
    "a_star":   (a_star,   "O((V+E) log V)", "O(V)", True, True, "A* (Manhattan)"),
}


@pathfinding_bp.route("/api/pathfinding/run", methods=["POST"])
def run_pathfinding():
    body = request.get_json(silent=True) or {}
    algorithm = body.get("algorithm", "bfs")
    grid = body.get("grid", [])
    start = body.get("start", [0, 0])
    end = body.get("end", [0, 0])

    if algorithm not in ALGORITHMS:
        return jsonify({"ok": False, "error": f"Unknown algorithm: {algorithm}"}), 400
    if not grid:
        return jsonify({"ok": False, "error": "Invalid or missing grid"}), 400

    fn, time_c, space_c, optimal, weighted, name = ALGORITHMS[algorithm]
    snapshots = fn(grid, tuple(start), tuple(end))
    last = snapshots[-1] if snapshots else {}

    return jsonify({
        "ok": True,
        "snapshots": snapshots,
        "metadata": {
            "algorithm":        algorithm,
            "name":             name,
            "grid_rows":        len(grid),
            "grid_cols":        len(grid[0]) if grid else 0,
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
