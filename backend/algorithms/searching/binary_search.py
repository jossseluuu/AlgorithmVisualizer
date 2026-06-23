from typing import List, Dict, Any


def binary_search(array: List[int], target: int) -> List[Dict[str, Any]]:
    snapshots = []
    arr = sorted(array)  # binary search requires sorted input
    n = len(arr)
    stats = {"comparisons": 0}

    def _snapshot(low=-1, high=-1, mid=-1, found_at=-1, step=""):
        snapshots.append({
            "array":       arr.copy(),
            "low":         low,
            "high":        high,
            "mid":         mid,
            "found_at":    found_at,
            "target":      target,
            "comparisons": stats["comparisons"],
            "step":        step,
        })

    _snapshot(low=0, high=n - 1, step=f"Array sorted. Searching for {target}")

    low, high = 0, n - 1
    while low <= high:
        mid = (low + high) // 2
        stats["comparisons"] += 1
        _snapshot(low=low, high=high, mid=mid, step=f"mid={mid}, arr[mid]={arr[mid]}, target={target}")

        if arr[mid] == target:
            _snapshot(low=low, high=high, mid=mid, found_at=mid, step=f"Found {target} at index {mid}!")
            return snapshots
        elif arr[mid] < target:
            low = mid + 1
            _snapshot(low=low, high=high, mid=mid, step=f"{arr[mid]} < {target} — search right half")
        else:
            high = mid - 1
            _snapshot(low=low, high=high, mid=mid, step=f"{arr[mid]} > {target} — search left half")

    _snapshot(low=low, high=high, step=f"{target} not found in array.")
    return snapshots
