from typing import List, Dict, Any


def linear_search(array: List[int], target: int) -> List[Dict[str, Any]]:
    snapshots = []
    arr = array.copy()
    n = len(arr)
    stats = {"comparisons": 0}

    def _snapshot(current=-1, found_at=-1, step=""):
        snapshots.append({
            "array":       arr.copy(),
            "current":     current,
            "found_at":    found_at,
            "target":      target,
            "comparisons": stats["comparisons"],
            "step":        step,
        })

    _snapshot(step=f"Searching for {target} in array of {n} elements")

    for i in range(n):
        stats["comparisons"] += 1
        _snapshot(current=i, step=f"Checking index {i}: {arr[i]} == {target}?")
        if arr[i] == target:
            _snapshot(current=i, found_at=i, step=f"Found {target} at index {i}!")
            return snapshots

    _snapshot(step=f"{target} not found in array.")
    return snapshots
