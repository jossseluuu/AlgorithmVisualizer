from typing import List, Dict, Any


def heap_sort(array: List[int]) -> List[Dict[str, Any]]:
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

    def _heapify(size, root):
        largest = root
        left = 2 * root + 1
        right = 2 * root + 2

        if left < size:
            stats["comparisons"] += 1
            _snapshot(
                comparing=[largest, left],
                step=f"Comparing {arr[largest]} and {arr[left]}"
            )
            if arr[left] > arr[largest]:
                largest = left

        if right < size:
            stats["comparisons"] += 1
            _snapshot(
                comparing=[largest, right],
                step=f"Comparing {arr[largest]} and {arr[right]}"
            )
            if arr[right] > arr[largest]:
                largest = right

        if largest != root:
            arr[root], arr[largest] = arr[largest], arr[root]
            stats["swaps"] += 1
            _snapshot(
                swapping=[root, largest],
                step=f"Swapping {arr[root]} and {arr[largest]}"
            )
            _heapify(size, largest)

    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        _heapify(n, i)

    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        stats["swaps"] += 1
        sorted_indices.add(i)
        _snapshot(
            swapping=[0, i],
            step=f"Moving max {arr[i]} to sorted position {i}"
        )
        _heapify(i, 0)

    sorted_indices.add(0)
    _snapshot(step="Array is sorted!")
    return snapshots
