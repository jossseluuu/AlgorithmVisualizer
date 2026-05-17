from typing import List, Dict, Any


def shell_sort(array: List[int]) -> List[Dict[str, Any]]:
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

    gap = n // 2
    while gap > 0:
        _snapshot(step=f"Gap = {gap}")
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap:
                stats["comparisons"] += 1
                _snapshot(
                    comparing=[j - gap, j],
                    step=f"Comparing {arr[j - gap]} and {temp} (gap={gap})"
                )
                if arr[j - gap] > temp:
                    arr[j] = arr[j - gap]
                    stats["swaps"] += 1
                    _snapshot(
                        swapping=[j],
                        step=f"Shifting {arr[j]} right by gap {gap}"
                    )
                    j -= gap
                else:
                    break
            arr[j] = temp
        gap //= 2

    for i in range(n):
        sorted_indices.add(i)
    _snapshot(step="Array is sorted!")
    return snapshots
