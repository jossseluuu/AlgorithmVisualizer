from typing import List, Dict, Any


def selection_sort(array: List[int]) -> List[Dict[str, Any]]:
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
        min_idx = i
        for j in range(i + 1, n):
            stats["comparisons"] += 1
            _snapshot(
                comparing=[min_idx, j],
                step=f"Comparing {arr[min_idx]} and {arr[j]} — current min: {arr[min_idx]}"
            )
            if arr[j] < arr[min_idx]:
                min_idx = j

        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            stats["swaps"] += 1
            _snapshot(
                swapping=[i, min_idx],
                step=f"Placing {arr[i]} at index {i}"
            )

        sorted_indices.add(i)

    _snapshot(step="Array is sorted!")
    return snapshots
