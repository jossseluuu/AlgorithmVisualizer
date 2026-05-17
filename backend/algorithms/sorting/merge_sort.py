from typing import List, Dict, Any


def merge_sort(array: List[int]) -> List[Dict[str, Any]]:
    snapshots = []
    arr = array.copy()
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

    def _merge(left, mid, right):
        temp = arr[left:right + 1].copy()
        i, j, k = 0, mid - left + 1, left

        while i <= mid - left and j <= right - left:
            stats["comparisons"] += 1
            _snapshot(
                comparing=[left + i, left + j],
                step=f"Comparing {temp[i]} and {temp[j]}"
            )
            if temp[i] <= temp[j]:
                arr[k] = temp[i]
                i += 1
            else:
                arr[k] = temp[j]
                j += 1
            stats["swaps"] += 1
            _snapshot(swapping=[k], step=f"Placing {arr[k]} at index {k}")
            k += 1

        while i <= mid - left:
            arr[k] = temp[i]
            _snapshot(swapping=[k], step=f"Copying remaining: {arr[k]}")
            i += 1
            k += 1

        while j <= right - left:
            arr[k] = temp[j]
            _snapshot(swapping=[k], step=f"Copying remaining: {arr[k]}")
            j += 1
            k += 1

    def _sort(left, right):
        if left >= right:
            return
        mid = (left + right) // 2
        _sort(left, mid)
        _sort(mid + 1, right)
        _merge(left, mid, right)
        for idx in range(left, right + 1):
            sorted_indices.add(idx)

    _sort(0, len(arr) - 1)
    _snapshot(step="Array is sorted!")
    return snapshots
