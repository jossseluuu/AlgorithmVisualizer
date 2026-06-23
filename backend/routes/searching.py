from flask import Blueprint, request, jsonify
from algorithms.searching.linear_search import linear_search
from algorithms.searching.binary_search import binary_search

searching_bp = Blueprint("searching", __name__)

ALGORITHMS = {
    "linear_search": (linear_search, "O(n)",     "O(1)", "Linear Search"),
    "binary_search": (binary_search, "O(log n)", "O(1)", "Binary Search"),
}

MAX_ARRAY_SIZE = 200


@searching_bp.route("/api/searching/run", methods=["POST"])
def run_searching():
    body = request.get_json(silent=True) or {}
    algorithm = body.get("algorithm", "linear_search")
    array  = body.get("array", [])
    target = body.get("target")

    if algorithm not in ALGORITHMS:
        return jsonify({"ok": False, "error": f"Unknown algorithm: {algorithm}"}), 400
    if not isinstance(array, list) or not array:
        return jsonify({"ok": False, "error": "Field 'array' must be a non-empty list"}), 400
    if len(array) > MAX_ARRAY_SIZE:
        return jsonify({"ok": False, "error": f"Array too large (max {MAX_ARRAY_SIZE})"}), 400
    if not all(isinstance(x, (int, float)) for x in array):
        return jsonify({"ok": False, "error": "All array elements must be numbers"}), 400
    if target is None or not isinstance(target, (int, float)):
        return jsonify({"ok": False, "error": "Field 'target' must be a number"}), 400

    fn, time_c, space_c, name = ALGORITHMS[algorithm]
    snapshots = fn([int(x) for x in array], int(target))
    last = snapshots[-1] if snapshots else {}

    return jsonify({
        "ok": True,
        "snapshots": snapshots,
        "metadata": {
            "algorithm":        algorithm,
            "name":             name,
            "input_size":       len(array),
            "target":           int(target),
            "total_steps":      len(snapshots),
            "comparisons":      last.get("comparisons", 0),
            "found":            last.get("found_at", -1) >= 0,
            "found_at":         last.get("found_at", -1),
            "time_complexity":  time_c,
            "space_complexity": space_c,
        },
        "error": None,
    })
