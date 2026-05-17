from typing import List, Dict, Any


def insertion_sort(array: List[int]) -> List[Dict[str, Any]]:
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

    sorted_indices.add(0)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        _snapshot(
            comparing=[i],
            step=f"Inserting {key} into sorted portion"
        )
        while j >= 0:
            stats["comparisons"] += 1
            _snapshot(
                comparing=[j, j + 1],
                step=f"Comparing {arr[j]} > {key}?"
            )
            if arr[j] > key:
                arr[j + 1] = arr[j]
                stats["swaps"] += 1
                _snapshot(
                    swapping=[j + 1],
                    step=f"Shifting {arr[j + 1]} right"
                )
                j -= 1
            else:
                break
        arr[j + 1] = key
        sorted_indices.add(i)

    _snapshot(step="Array is sorted!")
    return snapshots
