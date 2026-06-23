from flask import Blueprint, request, jsonify
from algorithms.sorting.bubble_sort import bubble_sort
from algorithms.sorting.selection_sort import selection_sort
from algorithms.sorting.insertion_sort import insertion_sort
from algorithms.sorting.merge_sort import merge_sort
from algorithms.sorting.quick_sort import quick_sort
from algorithms.sorting.heap_sort import heap_sort
from algorithms.sorting.shell_sort import shell_sort

sorting_bp = Blueprint("sorting", __name__)

ALGORITHMS = {
    "bubble_sort":    (bubble_sort,    "O(n²)",       "O(1)",     True,  "Bubble Sort"),
    "selection_sort": (selection_sort, "O(n²)",       "O(1)",     False, "Selection Sort"),
    "insertion_sort": (insertion_sort, "O(n²)",       "O(1)",     True,  "Insertion Sort"),
    "merge_sort":     (merge_sort,     "O(n log n)",  "O(n)",     True,  "Merge Sort"),
    "quick_sort":     (quick_sort,     "O(n log n)",  "O(log n)", False, "Quick Sort"),
    "heap_sort":      (heap_sort,      "O(n log n)",  "O(1)",     False, "Heap Sort"),
    "shell_sort":     (shell_sort,     "O(n log² n)", "O(1)",     False, "Shell Sort"),
}

MAX_ARRAY_SIZE = 200


@sorting_bp.route("/api/sorting/run", methods=["POST"])
def run_sorting():
    body = request.get_json(silent=True) or {}
    algorithm = body.get("algorithm", "bubble_sort")
    array = body.get("array", [])

    if algorithm not in ALGORITHMS:
        return jsonify({"ok": False, "error": f"Unknown algorithm: {algorithm}"}), 400
    if not isinstance(array, list) or not array:
        return jsonify({"ok": False, "error": "Field 'array' must be a non-empty list"}), 400
    if len(array) > MAX_ARRAY_SIZE:
        return jsonify({"ok": False, "error": f"Array too large (max {MAX_ARRAY_SIZE})"}), 400
    if not all(isinstance(x, (int, float)) for x in array):
        return jsonify({"ok": False, "error": "All array elements must be numbers"}), 400

    fn, time_c, space_c, stable, name = ALGORITHMS[algorithm]
    snapshots = fn([int(x) for x in array])
    last = snapshots[-1] if snapshots else {}

    return jsonify({
        "ok": True,
        "snapshots": snapshots,
        "metadata": {
            "algorithm":        algorithm,
            "name":             name,
            "input_size":       len(array),
            "total_steps":      len(snapshots),
            "comparisons":      last.get("comparisons", 0),
            "swaps":            last.get("swaps", 0),
            "time_complexity":  time_c,
            "space_complexity": space_c,
            "stable":           stable,
        },
        "error": None,
    })
