from typing import List, Dict, Any


def bubble_sort(array: List[int]) -> List[Dict[str, Any]]:
    snapshots = []
    arr = array.copy()
    n = len(arr)
    sorted_indices = set()
    stats = {"comparisons": 0, "swaps": 0}

    def _snapshot(comparing=[], swapping=[], step=""):
        snapshots.append({
            "array":       arr.copy(),
            "comparing":   list(comparing),
            "swapping":    list(swapping),
            "sorted":      list(sorted_indices),
            "pivot":       [],
            "step":        step,
            "comparisons": stats["comparisons"],
            "swaps":       stats["swaps"],
        })

    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            stats["comparisons"] += 1
            _snapshot(
                comparing=[j, j + 1],
                step=f"Comparing {arr[j]} and {arr[j + 1]}"
            )
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                stats["swaps"] += 1
                swapped = True
                _snapshot(
                    swapping=[j, j + 1],
                    step=f"Swapping {arr[j]} and {arr[j + 1]}"
                )
        sorted_indices.add(n - i - 1)
        if not swapped:
            for k in range(n - i - 1):
                sorted_indices.add(k)
            break

    _snapshot(step="Array is sorted!")
    return snapshots
