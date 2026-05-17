from flask import Blueprint, request, jsonify
from algorithms.data_structures.bst import bst_operations
from algorithms.data_structures.heap import heap_operations
from algorithms.data_structures.trie import trie_operations
from algorithms.data_structures.stack_queue import stack_operations, queue_operations

structures_bp = Blueprint("structures", __name__)


@structures_bp.route("/api/structures/run", methods=["POST"])
def run_structure():
    body = request.get_json(silent=True) or {}
    structure = body.get("structure", "bst")
    operation = body.get("operation", "insert")
    value = body.get("value")
    word = body.get("word", "")
    tree_data = body.get("tree", None)
    heap_data = body.get("heap", None)
    heap_type = body.get("heap_type", "min")
    stack_data = body.get("stack", None)
    queue_data = body.get("queue", None)
    trie_words = body.get("trie_words", None)

    snapshots = []

    if structure == "bst":
        int_val = int(value) if value is not None else 0
        snapshots = bst_operations(operation, int_val, tree_data)
        meta = {
            "structure":        "bst",
            "operation":        operation,
            "time_complexity":  "O(log n) avg",
            "space_complexity": "O(n)",
        }

    elif structure == "heap":
        int_val = int(value) if value is not None else None
        snapshots = heap_operations(operation, int_val, heap_data, heap_type)
        meta = {
            "structure":        f"{heap_type}_heap",
            "operation":        operation,
            "time_complexity":  "O(log n)",
            "space_complexity": "O(n)",
        }

    elif structure == "trie":
        snapshots = trie_operations(operation, word, trie_words)
        meta = {
            "structure":        "trie",
            "operation":        operation,
            "time_complexity":  "O(m) where m = word length",
            "space_complexity": "O(alphabet × m)",
        }

    elif structure == "stack":
        int_val = int(value) if value is not None else None
        snapshots = stack_operations(operation, int_val, stack_data)
        meta = {
            "structure":        "stack",
            "operation":        operation,
            "time_complexity":  "O(1)",
            "space_complexity": "O(n)",
        }

    elif structure == "queue":
        int_val = int(value) if value is not None else None
        snapshots = queue_operations(operation, int_val, queue_data)
        meta = {
            "structure":        "queue",
            "operation":        operation,
            "time_complexity":  "O(1)",
            "space_complexity": "O(n)",
        }

    else:
        return jsonify({"ok": False, "error": f"Unknown structure: {structure}"}), 400

    return jsonify({
        "ok":        True,
        "snapshots": snapshots,
        "metadata":  {**meta, "total_steps": len(snapshots)},
        "error":     None,
    })
