from typing import List, Dict, Any


def quick_sort(array: List[int]) -> List[Dict[str, Any]]:
    snapshots = []
    arr = array.copy()
    sorted_indices = set()
    stats = {"comparisons": 0, "swaps": 0}

    def _snapshot(comparing=[], swapping=[], pivot=[], step=""):
        snapshots.append({
            "array":       arr.copy(),
            "comparing":   list(comparing),
            "swapping":    list(swapping),
            "sorted":      list(sorted_indices),
            "pivot":       list(pivot),
            "step":        step,
            "comparisons": stats["comparisons"],
            "swaps":       stats["swaps"],
        })

    def _partition(low, high):
        pivot_val = arr[high]
        _snapshot(pivot=[high], step=f"Pivot selected: {pivot_val}")
        i = low - 1

        for j in range(low, high):
            stats["comparisons"] += 1
            _snapshot(
                comparing=[j, high],
                pivot=[high],
                step=f"Comparing {arr[j]} with pivot {pivot_val}"
            )
            if arr[j] <= pivot_val:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                stats["swaps"] += 1
                _snapshot(
                    swapping=[i, j],
                    pivot=[high],
                    step=f"Swapping {arr[i]} and {arr[j]}"
                )

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        stats["swaps"] += 1
        _snapshot(
            swapping=[i + 1, high],
            step=f"Placing pivot {pivot_val} at index {i + 1}"
        )
        return i + 1

    def _sort(low, high):
        if low >= high:
            if low == high:
                sorted_indices.add(low)
            return
        pi = _partition(low, high)
        sorted_indices.add(pi)
        _sort(low, pi - 1)
        _sort(pi + 1, high)

    _sort(0, len(arr) - 1)
    for i in range(len(arr)):
        sorted_indices.add(i)
    _snapshot(step="Array is sorted!")
    return snapshots
