from flask import Blueprint, jsonify

meta_bp = Blueprint("meta", __name__)

ALGORITHMS_META = {
    "sorting": [
        {"id": "bubble_sort",       "name": "Bubble Sort",      "time": "O(n²)",         "space": "O(1)",       "stable": True},
        {"id": "selection_sort",    "name": "Selection Sort",   "time": "O(n²)",         "space": "O(1)",       "stable": False},
        {"id": "insertion_sort",    "name": "Insertion Sort",   "time": "O(n²)",         "space": "O(1)",       "stable": True},
        {"id": "merge_sort",        "name": "Merge Sort",       "time": "O(n log n)",    "space": "O(n)",       "stable": True},
        {"id": "quick_sort",        "name": "Quick Sort",       "time": "O(n log n)",    "space": "O(log n)",   "stable": False},
        {"id": "heap_sort",         "name": "Heap Sort",        "time": "O(n log n)",    "space": "O(1)",       "stable": False},
        {"id": "shell_sort",        "name": "Shell Sort",       "time": "O(n log² n)",   "space": "O(1)",       "stable": False},
    ],
    "pathfinding": [
        {"id": "bfs",         "name": "BFS",              "optimal": True,    "weighted": False},
        {"id": "dfs",         "name": "DFS",              "optimal": False,   "weighted": False},
        {"id": "dijkstra",    "name": "Dijkstra",         "optimal": True,    "weighted": True},
        {"id": "a_star",      "name": "A* (Manhattan)",   "optimal": True,    "weighted": True},
    ],
    "searching": [
        {"id": "linear_search",   "name": "Linear Search",   "time": "O(n)",        "space": "O(1)"},
        {"id": "binary_search",   "name": "Binary Search",   "time": "O(log n)",    "space": "O(1)"},
    ],
    "structures": [
        {"id": "bst",     "name": "Binary Search Tree",    "operations": ["insert", "search", "delete", "inorder"]},
        {"id": "heap",    "name": "Min/Max Heap",          "operations": ["insert", "extract", "heapify"]},
        {"id": "trie",    "name": "Trie",                  "operations": ["insert", "search", "delete", "autocomplete"]},
        {"id": "stack",   "name": "Stack",                 "operations": ["push", "pop", "peek"]},
        {"id": "queue",   "name": "Queue",                 "operations": ["enqueue", "dequeue", "peek"]},
    ],
}

@meta_bp.route("/api/algorithms", methods=["GET"])
def get_algorithms():
    return jsonify({"ok": True, "algorithms": ALGORITHMS_META})