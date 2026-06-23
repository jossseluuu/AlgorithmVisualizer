from flask import Blueprint, request, jsonify
from algorithms.dataStructures.bst import bst_operations
from algorithms.dataStructures.heap import heap_operations
from algorithms.dataStructures.trie import trie_operations
from algorithms.dataStructures.stack_queue import stack_operations, queue_operations

structures_bp = Blueprint("structures", __name__)

VALID_STRUCTURES = {"bst", "heap", "trie", "stack", "queue"}

VALID_OPERATIONS = {
    "bst":   {"insert", "search", "delete", "inorder"},
    "heap":  {"insert", "extract", "heapify"},
    "trie":  {"insert", "search", "delete", "autocomplete"},
    "stack": {"push", "pop", "peek"},
    "queue": {"enqueue", "dequeue", "peek"},
}

COMPLEXITY = {
    "bst":   {"time": "O(log n) avg", "space": "O(n)"},
    "heap":  {"time": "O(log n)",     "space": "O(n)"},
    "trie":  {"time": "O(m)",         "space": "O(alphabet × m)"},
    "stack": {"time": "O(1)",         "space": "O(n)"},
    "queue": {"time": "O(1)",         "space": "O(n)"},
}


@structures_bp.route("/api/structures/run", methods=["POST"])
def run_structure():
    body = request.get_json(silent=True) or {}
    structure = body.get("structure", "bst")
    operation = body.get("operation", "insert")

    if structure not in VALID_STRUCTURES:
        return jsonify({"ok": False, "error": f"Unknown structure: {structure}"}), 400
    if operation not in VALID_OPERATIONS[structure]:
        valid = ", ".join(sorted(VALID_OPERATIONS[structure]))
        return jsonify({"ok": False, "error": f"Invalid operation '{operation}' for {structure}. Valid: {valid}"}), 400

    value      = body.get("value")
    word       = body.get("word", "")
    tree_data  = body.get("tree", [])
    heap_data  = body.get("heap", [])
    heap_type  = body.get("heap_type", "min")
    stack_data = body.get("stack", [])
    queue_data = body.get("queue", [])
    trie_words = body.get("trie_words", [])

    snapshots = []

    if structure == "bst":
        int_val = int(value) if value is not None else 0
        snapshots = bst_operations(operation, int_val, tree_data)

    elif structure == "heap":
        if heap_type not in ("min", "max"):
            return jsonify({"ok": False, "error": "Field 'heap_type' must be 'min' or 'max'"}), 400
        int_val = int(value) if value is not None else None
        snapshots = heap_operations(operation, int_val, heap_data, heap_type)

    elif structure == "trie":
        if not isinstance(word, str):
            return jsonify({"ok": False, "error": "Field 'word' must be a string"}), 400
        snapshots = trie_operations(operation, word, trie_words)

    elif structure == "stack":
        int_val = int(value) if value is not None else None
        snapshots = stack_operations(operation, int_val, stack_data)

    elif structure == "queue":
        int_val = int(value) if value is not None else None
        snapshots = queue_operations(operation, int_val, queue_data)

    c = COMPLEXITY[structure]
    return jsonify({
        "ok":       True,
        "snapshots": snapshots,
        "metadata": {
            "structure":        structure if structure != "heap" else f"{heap_type}_heap",
            "operation":        operation,
            "time_complexity":  c["time"],
            "space_complexity": c["space"],
            "total_steps":      len(snapshots),
        },
        "error": None,
    })
